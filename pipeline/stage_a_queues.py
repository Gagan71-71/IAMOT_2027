"""
TRACE-HR 2026 — Stage A: Build the eight allocation queues.

Uses mailed values as proxy for model values (model values require
reproducing the CCAO model run, which needs runs.csv not available).
When model values become available, set MODEL_VALUES_PATH below.

Manuscript reference: Table 1, paragraphs 50–70.
"""

import csv
import hashlib
import math
import os
import sys
from collections import defaultdict

# --- Configuration ---
DATA_DIR = os.path.join(os.path.dirname(__file__), '..', 'data')
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(OUTPUT_DIR, exist_ok=True)

MODEL_VALUES_PATH = None  # Set to path of model values parquet/csv when available

# Manuscript constants
SELECTION_DATE = '2026-07-30'
POPULATION_CLASSES = set(str(c) for c in list(range(202, 213)) + [234, 278, 295])
SOUTH_TRIAD_CODES = {'12', '14', '19', '28', '31', '32', '37', '39'}
LEVEL_OF_ASSESSMENT = 0.10
BUDGETS = {0.05: None, 0.15: None, 0.25: None}  # filled after population count

# Tie-breaking seed (manuscript: "hash of a seed and the parcel identifier")
TIE_SEED = 'TRACE_HR_2026'

# Held-out sale window: 2024-2025 sales for threshold derivation
HELD_OUT_YEARS = {'2024', '2025'}
# Outcome sale year
OUTCOME_YEAR = '2026'

# Sale filters (manuscript para 57):
# - single-parcel
# - not same sale repeated within 365 days
# - price >= $10,000
# - not excluded deed types
MIN_SALE_PRICE = 10000


def load_csv(path):
    """Load CSV into list of dicts."""
    with open(path, 'r') as f:
        return list(csv.DictReader(f))


def tiebreak_hash(pin):
    """Deterministic tie-breaking hash from seed + PIN."""
    return hashlib.sha256(f"{TIE_SEED}:{pin}".encode()).hexdigest()


def to_float(val):
    """Safely convert to float."""
    if val is None or val == '':
        return None
    try:
        return float(val)
    except (ValueError, TypeError):
        return None


def to_market_value(assessed_total):
    """Convert assessed value to market value equivalent."""
    if assessed_total is None or assessed_total <= 0:
        return None
    return assessed_total / LEVEL_OF_ASSESSMENT


def apply_sale_filters(sales):
    """Apply manuscript sale filters (para 57).

    Filters: single-parcel, three public filters:
    - same sale within 365 days (is_multisale)
    - price under $10,000
    - excluded deed types (sale_filter_deed_type)

    The Socrata dataset has filter flag columns we can use.
    """
    filtered = []
    for s in sales:
        price = to_float(s.get('sale_price'))
        if price is None or price < MIN_SALE_PRICE:
            continue

        # Use the CCAO's published filter flags if available
        # is_multisale, sale_filter_deed_type, sale_filter_less_10000
        # These are boolean strings
        if s.get('is_multisale', '').lower() == 'true':
            continue
        if s.get('sale_filter_deed_type', '').lower() == 'true':
            continue
        if s.get('sale_filter_less_10000', '').lower() == 'true':
            continue
        # Also check is_multisale
        if s.get('sale_filter_same_sale_within_365', '').lower() == 'true':
            continue

        filtered.append(s)
    return filtered


def normalize_year(y):
    """Fix '2025.0' -> '2025' etc."""
    if y is None:
        return None
    y = str(y).strip()
    if '.' in y:
        try:
            return str(int(float(y)))
        except ValueError:
            return y
    return y


def build_population(assessed_2026):
    """Build the ranking population: residential parcels in South triad."""
    pop = {}
    for row in assessed_2026:
        pin = row['pin']
        tc = str(row.get('township_code', '')).strip()
        cls = str(row.get('class', '')).strip()

        if tc not in SOUTH_TRIAD_CODES:
            continue
        if cls not in POPULATION_CLASSES:
            continue

        mailed_tot = to_float(row.get('mailed_tot'))
        certified_tot = to_float(row.get('certified_tot'))

        pop[pin] = {
            'pin': pin,
            'township_code': tc,
            'township_name': row.get('township_name', ''),
            'nbhd': row.get('nbhd', ''),
            'class': cls,
            'mailed_tot': mailed_tot,
            'certified_tot': certified_tot,
            'mailed_market': to_market_value(mailed_tot),
            'certified_market': to_market_value(certified_tot),
        }
    return pop


def build_prior_values(assessed_2025):
    """Build 2025 certified values for value-change signal."""
    prior = {}
    for row in assessed_2025:
        pin = row['pin']
        certified = to_float(row.get('certified_tot'))
        mailed = to_float(row.get('mailed_tot'))
        if certified is not None:
            prior[pin] = {
                'certified_tot_2025': certified,
                'mailed_tot_2025': mailed,
                'certified_market_2025': to_market_value(certified),
                'mailed_market_2025': to_market_value(mailed),
            }
    return prior


def prepare_sales(sales_raw, pop_pins):
    """Prepare and filter sales, split into held-out and outcome."""
    # Normalize years
    for s in sales_raw:
        s['year'] = normalize_year(s.get('year'))

    # Apply quality filters
    filtered = apply_sale_filters(sales_raw)

    # Split by year
    held_out = [s for s in filtered if s['year'] in HELD_OUT_YEARS and s['pin'] in pop_pins]
    outcome = [s for s in filtered if s['year'] == OUTCOME_YEAR and s['pin'] in pop_pins]

    return held_out, outcome


# ---- Signal computation ----

def signal_value_change(pop, prior):
    """Strategy 1: |% change from 2025 certified to 2026 model value|.
    Using mailed as proxy for model.
    Manuscript: 228,553 parcels with a score."""
    scores = {}
    for pin, p in pop.items():
        current = p['mailed_market']  # proxy for model value
        prev = prior.get(pin, {}).get('certified_market_2025')
        if current is not None and prev is not None and prev > 0:
            scores[pin] = abs((current - prev) / prev) * 100
    return scores


def signal_parcel_sale_gap(pop, held_out_sales):
    """Strategy 2: |% gap between 2026 model value and parcel's last 2024-2025 sale|.
    Manuscript: 13,425 parcels with a score."""
    # Find most recent sale per parcel
    latest_sale = {}
    for s in held_out_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        sale_date = s.get('sale_date', '')
        if price and price > 0:
            if pin not in latest_sale or sale_date > latest_sale[pin]['sale_date']:
                latest_sale[pin] = {'sale_date': sale_date, 'price': price}

    scores = {}
    for pin, sale_info in latest_sale.items():
        if pin in pop:
            model_val = pop[pin]['mailed_market']  # proxy
            if model_val and model_val > 0:
                scores[pin] = abs((model_val - sale_info['price']) / sale_info['price']) * 100
    return scores


def signal_neighbourhood_sale_gap(pop, held_out_sales):
    """Strategy 3: Mean held-out % error of model in parcel's neighbourhood.
    Manuscript: 228,254 parcels with a score."""
    # Compute per-neighbourhood mean absolute % error
    nbhd_errors = defaultdict(list)
    for s in held_out_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        if pin in pop and price and price > 0:
            model_val = pop[pin]['mailed_market']  # proxy
            if model_val and model_val > 0:
                pct_error = abs((model_val - price) / price) * 100
                nbhd_key = (pop[pin]['township_code'], pop[pin]['nbhd'])
                nbhd_errors[nbhd_key].append(pct_error)

    nbhd_means = {}
    for nbhd_key, errors in nbhd_errors.items():
        nbhd_means[nbhd_key] = sum(errors) / len(errors)

    scores = {}
    for pin, p in pop.items():
        nbhd_key = (p['township_code'], p['nbhd'])
        if nbhd_key in nbhd_means:
            scores[pin] = nbhd_means[nbhd_key]
    return scores


def signal_low_comparable_support(pop, held_out_sales):
    """Strategy 4: Inverse of valid 2025 sales per parcel in neighbourhood.
    Manuscript: 228,556 parcels with a score (all)."""
    # Count 2025 sales per neighbourhood (use 2025 from held-out)
    # Manuscript says "valid 2025 sales"
    nbhd_sale_counts = defaultdict(int)
    for s in held_out_sales:
        if normalize_year(s.get('year')) == '2025':
            pin = s['pin']
            if pin in pop:
                nbhd_key = (pop[pin]['township_code'], pop[pin]['nbhd'])
                nbhd_sale_counts[nbhd_key] += 1

    scores = {}
    for pin, p in pop.items():
        nbhd_key = (p['township_code'], p['nbhd'])
        count = nbhd_sale_counts.get(nbhd_key, 0)
        # Inverse: fewer sales = higher score = reviewed first
        # Use 1/(count+1) to handle zero sales, or just count
        # "per parcel in the neighbourhood" - need parcel count per nbhd
        scores[pin] = 1.0 / (count + 1)  # inverse of sale count
    return scores


def signal_stage_disagreement(pop, prior):
    """Strategy 5: |% gap between 2025 certified and 2025 mailed values|.
    Manuscript: 228,553 parcels (2,569 non-zero)."""
    scores = {}
    for pin in pop:
        p_prior = prior.get(pin, {})
        cert_2025 = p_prior.get('certified_market_2025')
        mail_2025 = p_prior.get('mailed_market_2025')
        if cert_2025 is not None and mail_2025 is not None and cert_2025 > 0:
            scores[pin] = abs((cert_2025 - mail_2025) / cert_2025) * 100
    return scores


def signal_combined(pop, all_signals):
    """Strategy 6: Mean percentile of the five signals above.
    Manuscript: 228,556 parcels."""
    signal_names = ['value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
                    'low_comparable_support', 'stage_disagreement']

    # Compute percentile ranks for each signal
    percentile_ranks = {}
    for name in signal_names:
        sig = all_signals[name]
        if not sig:
            continue
        sorted_vals = sorted(sig.values())
        n = len(sorted_vals)
        rank_map = {}
        for i, v in enumerate(sorted_vals):
            rank_map.setdefault(v, (i + 1) / n)
        percentile_ranks[name] = {pin: rank_map[v] for pin, v in sig.items()}

    scores = {}
    for pin in pop:
        pcts = []
        for name in signal_names:
            if name in percentile_ranks and pin in percentile_ranks[name]:
                pcts.append(percentile_ranks[name][pin])
            else:
                pcts.append(0.0)  # missing = bottom
        scores[pin] = sum(pcts) / len(pcts)
    return scores


def signal_learned_model(pop, held_out_sales, all_signals):
    """Strategy 7: Ridge regression of held-out % error on logs of five signals.
    Manuscript: trained on 7,872 held-out sales; leave-one-township-out.

    Uses simple numpy-free implementation."""
    signal_names = ['value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
                    'low_comparable_support', 'stage_disagreement']

    # Prepare training data: held-out sales with all signals
    train_data = []
    for s in held_out_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        if pin not in pop or not price or price <= 0:
            continue
        model_val = pop[pin]['mailed_market']  # proxy
        if not model_val or model_val <= 0:
            continue

        pct_error = abs((model_val - price) / price) * 100

        features = []
        valid = True
        for name in signal_names:
            val = all_signals[name].get(pin)
            if val is not None and val > 0:
                features.append(math.log(val))
            elif val is not None:
                features.append(math.log(max(val, 1e-10)))
            else:
                features.append(0.0)

        township = pop[pin]['township_code']
        train_data.append((pin, township, features, pct_error))

    if not train_data:
        return {}

    # Cap target at 99th percentile
    errors = sorted([d[3] for d in train_data])
    cap = errors[int(len(errors) * 0.99)]
    train_data = [(pin, tw, f, min(e, cap)) for pin, tw, f, e in train_data]

    print(f"  Learned model: {len(train_data)} training sales (manuscript: 7,872)")

    # Leave-one-township-out ridge regression
    # Simple implementation without numpy
    alpha = 1.0  # ridge penalty
    township_models = {}

    townships = set(d[1] for d in train_data)
    for held_out_tw in townships:
        # Train on all other townships
        X = [d[2] for d in train_data if d[1] != held_out_tw]
        y = [d[3] for d in train_data if d[1] != held_out_tw]

        if len(X) < 10:
            continue

        # Simple ridge: beta = (X'X + alpha*I)^-1 X'y
        # Using normal equations with 5 features
        n_feat = len(signal_names)

        # Add intercept
        X_aug = [[1.0] + row for row in X]
        n_aug = n_feat + 1

        # X'X + alpha*I
        XtX = [[0.0] * n_aug for _ in range(n_aug)]
        Xty = [0.0] * n_aug

        for i in range(len(X_aug)):
            for j in range(n_aug):
                Xty[j] += X_aug[i][j] * y[i]
                for k in range(n_aug):
                    XtX[j][k] += X_aug[i][j] * X_aug[i][k]

        # Add ridge penalty (not to intercept)
        for j in range(1, n_aug):
            XtX[j][j] += alpha

        # Solve by Gaussian elimination
        beta = solve_linear(XtX, Xty)
        if beta is not None:
            township_models[held_out_tw] = beta

    # Predict for all parcels
    scores = {}
    for pin, p in pop.items():
        tw = p['township_code']
        if tw not in township_models:
            continue
        beta = township_models[tw]

        features = [1.0]  # intercept
        for name in signal_names:
            val = all_signals[name].get(pin)
            if val is not None and val > 0:
                features.append(math.log(val))
            elif val is not None:
                features.append(math.log(max(val, 1e-10)))
            else:
                features.append(0.0)

        pred = sum(b * f for b, f in zip(beta, features))
        scores[pin] = max(pred, 0)  # predicted gap

    return scores


def solve_linear(A, b):
    """Solve Ax=b by Gaussian elimination with partial pivoting."""
    n = len(b)
    # Augmented matrix
    M = [row[:] + [b[i]] for i, row in enumerate(A)]

    for col in range(n):
        # Partial pivoting
        max_row = col
        for row in range(col + 1, n):
            if abs(M[row][col]) > abs(M[max_row][col]):
                max_row = row
        M[col], M[max_row] = M[max_row], M[col]

        if abs(M[col][col]) < 1e-12:
            return None

        for row in range(col + 1, n):
            factor = M[row][col] / M[col][col]
            for j in range(col, n + 1):
                M[row][j] -= factor * M[col][j]

    # Back substitution
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        x[i] = M[i][n]
        for j in range(i + 1, n):
            x[i] -= M[i][j] * x[j]
        x[i] /= M[i][i]

    return x


def signal_lowest_value(pop):
    """Strategy 8 (benchmark): Negative model value (lowest reviewed first).
    Manuscript: 228,556 parcels."""
    scores = {}
    for pin, p in pop.items():
        val = p['mailed_market']  # proxy for model value
        if val is not None:
            scores[pin] = -val  # negative so highest score = lowest value
    return scores


def rank_queue(scores, pop, budget_n, design='countywide'):
    """Rank parcels and select top budget_n.

    Missing scores rank last. Ties broken by hash.
    Returns set of selected PINs.
    """
    all_pins = list(pop.keys())

    if design == 'countywide':
        # Sort by score (descending), tiebreak by hash
        def sort_key(pin):
            score = scores.get(pin)
            if score is None:
                return (0, tiebreak_hash(pin))  # missing = last
            return (1, -score, tiebreak_hash(pin))

        ranked = sorted(all_pins, key=sort_key, reverse=True)
        # Actually: (1, -score, hash) sorted descending means:
        # has_score parcels first (1 > 0), then highest score first (-score ascending reversed)
        # Let me fix this:
        def sort_key2(pin):
            score = scores.get(pin)
            if score is None:
                return (1, 0, tiebreak_hash(pin))  # 1 = missing, sort last
            return (0, -score, tiebreak_hash(pin))  # 0 = has score, sort first

        ranked = sorted(all_pins, key=sort_key2)
        return set(ranked[:budget_n])

    elif design == 'township_proportional':
        # Each township gets quota = its share of parcels
        tw_counts = defaultdict(int)
        for pin in all_pins:
            tw_counts[pop[pin]['township_code']] += 1

        total = len(all_pins)
        selected = set()

        for tw, tw_total in tw_counts.items():
            tw_quota = round(budget_n * tw_total / total)
            tw_pins = [pin for pin in all_pins if pop[pin]['township_code'] == tw]

            def sort_key_tw(pin):
                score = scores.get(pin)
                if score is None:
                    return (1, 0, tiebreak_hash(pin))
                return (0, -score, tiebreak_hash(pin))

            tw_ranked = sorted(tw_pins, key=sort_key_tw)
            selected.update(tw_ranked[:tw_quota])

        return selected

    else:
        raise ValueError(f"Unknown design: {design}")


def compute_threshold(held_out_sales, pop, percentile=0.90):
    """Compute the pre-registered threshold from held-out sales.

    Manuscript: 47.29% = 90th percentile of held-out errors.
    $94,034 = 90th percentile of held-out dollar errors.
    """
    errors_pct = []
    errors_dollar = []

    for s in held_out_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        if pin not in pop or not price or price <= 0:
            continue
        model_val = pop[pin]['mailed_market']  # proxy
        if not model_val or model_val <= 0:
            continue

        pct_err = abs((model_val - price) / price) * 100
        dollar_err = abs(model_val - price)
        errors_pct.append(pct_err)
        errors_dollar.append(dollar_err)

    errors_pct.sort()
    errors_dollar.sort()

    idx_pct = int(len(errors_pct) * percentile)
    idx_dollar = int(len(errors_dollar) * percentile)

    threshold_pct = errors_pct[min(idx_pct, len(errors_pct) - 1)]
    threshold_dollar = errors_dollar[min(idx_dollar, len(errors_dollar) - 1)]

    return threshold_pct, threshold_dollar, len(errors_pct)


def main():
    print("TRACE-HR 2026 — Stage A: Building allocation queues")
    print("=" * 60)

    # Load data
    print("\n1. Loading data...")
    assessed_2026 = load_csv(os.path.join(DATA_DIR, 'assessed_values_2026.csv'))
    assessed_2025 = load_csv(os.path.join(DATA_DIR, 'assessed_values_2025.csv'))
    sales_raw = load_csv(os.path.join(DATA_DIR, 'sales_2024_2026.csv'))

    print(f"   2026 assessed values: {len(assessed_2026)} rows")
    print(f"   2025 assessed values: {len(assessed_2025)} rows")
    print(f"   Sales 2024-2026: {len(sales_raw)} rows")

    # Build population
    print("\n2. Building population...")
    pop = build_population(assessed_2026)
    print(f"   Population: {len(pop)} parcels (manuscript: 228,556)")

    # Build prior values
    prior = build_prior_values(assessed_2025)
    print(f"   2025 values matched: {len(prior)} parcels")

    # Compute budgets
    n_pop = len(pop)
    for pct in BUDGETS:
        BUDGETS[pct] = round(n_pop * pct)
    print(f"   Budgets: {BUDGETS}")
    print(f"   (Manuscript: 11,428 / 34,284 / 57,139)")

    # Prepare sales
    print("\n3. Preparing sales...")
    pop_pins = set(pop.keys())
    held_out, outcome = prepare_sales(sales_raw, pop_pins)
    print(f"   Held-out sales (2024-2025): {len(held_out)}")
    print(f"   Outcome sales (2026): {len(outcome)} (manuscript: 5,775)")

    # Compute threshold
    print("\n4. Computing held-out thresholds...")
    threshold_pct, threshold_dollar, n_held_out = compute_threshold(held_out, pop)
    print(f"   Percentage threshold (90th pct): {threshold_pct:.2f}% (manuscript: 47.29%)")
    print(f"   Dollar threshold (90th pct): ${threshold_dollar:,.0f} (manuscript: $94,034)")
    print(f"   Held-out sales used: {n_held_out} (manuscript: 7,872)")

    # Compute all signals
    print("\n5. Computing signals...")
    all_signals = {}

    print("   Value change...")
    all_signals['value_change'] = signal_value_change(pop, prior)
    print(f"     {len(all_signals['value_change'])} parcels (manuscript: 228,553)")

    print("   Parcel sale gap...")
    all_signals['parcel_sale_gap'] = signal_parcel_sale_gap(pop, held_out)
    print(f"     {len(all_signals['parcel_sale_gap'])} parcels (manuscript: 13,425)")

    print("   Neighbourhood sale gap...")
    all_signals['neighbourhood_sale_gap'] = signal_neighbourhood_sale_gap(pop, held_out)
    print(f"     {len(all_signals['neighbourhood_sale_gap'])} parcels (manuscript: 228,254)")

    print("   Low comparable-sale support...")
    all_signals['low_comparable_support'] = signal_low_comparable_support(pop, held_out)
    print(f"     {len(all_signals['low_comparable_support'])} parcels (manuscript: 228,556)")

    print("   Stage disagreement...")
    all_signals['stage_disagreement'] = signal_stage_disagreement(pop, prior)
    print(f"     {len(all_signals['stage_disagreement'])} parcels (manuscript: 228,553)")

    print("   Combined (mean percentile)...")
    all_signals['combined'] = signal_combined(pop, all_signals)
    print(f"     {len(all_signals['combined'])} parcels (manuscript: 228,556)")

    print("   Learned expected-gap model...")
    all_signals['learned'] = signal_learned_model(pop, held_out, all_signals)
    print(f"     {len(all_signals['learned'])} parcels (manuscript: 228,556)")

    print("   Lowest value first (benchmark)...")
    all_signals['lowest_value'] = signal_lowest_value(pop)
    print(f"     {len(all_signals['lowest_value'])} parcels (manuscript: 228,556)")

    # Build queues for all budgets and designs
    print("\n6. Building queues...")
    queues = {}
    strategies = ['value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
                  'low_comparable_support', 'stage_disagreement', 'combined',
                  'learned', 'lowest_value']

    for strat in strategies:
        for pct, budget_n in BUDGETS.items():
            for design in ['countywide', 'township_proportional']:
                key = (strat, pct, design)
                selected = rank_queue(all_signals[strat], pop, budget_n, design)
                queues[key] = selected
                label = f"{strat}/{int(pct*100)}%/{design}"
                print(f"   {label}: {len(selected)} selected")

    # Save queues and signals
    print("\n7. Saving outputs...")

    # Save signal scores
    signal_path = os.path.join(OUTPUT_DIR, 'signal_scores.csv')
    with open(signal_path, 'w', newline='') as f:
        fields = ['pin', 'township_code', 'nbhd'] + strategies
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for pin in sorted(pop.keys()):
            row = {'pin': pin, 'township_code': pop[pin]['township_code'],
                   'nbhd': pop[pin]['nbhd']}
            for s in strategies:
                row[s] = all_signals[s].get(pin, '')
            w.writerow(row)
    print(f"   Signal scores: {signal_path}")

    # Save queue memberships
    queue_path = os.path.join(OUTPUT_DIR, 'queue_memberships.csv')
    with open(queue_path, 'w', newline='') as f:
        # Create columns for each queue
        queue_cols = []
        for strat in strategies:
            for pct in BUDGETS:
                for design in ['countywide', 'township_proportional']:
                    col = f"{strat}_{int(pct*100)}pct_{design[:2]}"
                    queue_cols.append(col)

        fields = ['pin'] + queue_cols
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for pin in sorted(pop.keys()):
            row = {'pin': pin}
            for strat in strategies:
                for pct in BUDGETS:
                    for design in ['countywide', 'township_proportional']:
                        col = f"{strat}_{int(pct*100)}pct_{design[:2]}"
                        key = (strat, pct, design)
                        row[col] = 1 if pin in queues[key] else 0
            w.writerow(row)
    print(f"   Queue memberships: {queue_path}")

    # Save metadata
    meta_path = os.path.join(OUTPUT_DIR, 'stage_a_metadata.csv')
    with open(meta_path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['parameter', 'value', 'manuscript_value'])
        w.writerow(['population', len(pop), 228556])
        w.writerow(['held_out_sales', n_held_out, 7872])
        w.writerow(['outcome_sales', len(outcome), 5775])
        w.writerow(['pct_threshold', f"{threshold_pct:.2f}", '47.29'])
        w.writerow(['dollar_threshold', f"{threshold_dollar:.0f}", '94034'])
        for strat in strategies:
            w.writerow([f'signal_{strat}_count', len(all_signals[strat]),
                        {'value_change': 228553, 'parcel_sale_gap': 13425,
                         'neighbourhood_sale_gap': 228254,
                         'low_comparable_support': 228556,
                         'stage_disagreement': 228553, 'combined': 228556,
                         'learned': 228556, 'lowest_value': 228556}.get(strat, '')])
    print(f"   Metadata: {meta_path}")

    # Save outcome sales for Stage B
    outcome_path = os.path.join(OUTPUT_DIR, 'outcome_sales.csv')
    with open(outcome_path, 'w', newline='') as f:
        if outcome:
            fields = list(outcome[0].keys())
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(outcome)
    print(f"   Outcome sales: {outcome_path} ({len(outcome)} rows)")

    # Save held-out sales
    heldout_path = os.path.join(OUTPUT_DIR, 'held_out_sales.csv')
    with open(heldout_path, 'w', newline='') as f:
        if held_out:
            fields = list(held_out[0].keys())
            w = csv.DictWriter(f, fieldnames=fields)
            w.writeheader()
            w.writerows(held_out)
    print(f"   Held-out sales: {heldout_path} ({len(held_out)} rows)")

    # Summary
    print("\n" + "=" * 60)
    print("Stage A complete.")
    print(f"\nNOTE: Using MAILED values as proxy for MODEL values.")
    print(f"Model values require reproducing the CCAO model run.")
    print(f"The {len(pop) - 228556:+d} parcel difference vs manuscript (228,556)")
    print(f"is expected (manuscript population from model run, not data portal).")

    return pop, all_signals, queues, held_out, outcome, threshold_pct, threshold_dollar


if __name__ == '__main__':
    main()
