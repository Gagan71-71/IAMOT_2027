"""
TRACE-HR 2026 — Stage B: Evaluate outcomes and run statistical tests.

Reads queues from Stage A, evaluates against 2026 sales.
Manuscript reference: Sections 4.3–4.4, 5.1–5.6.
"""

import csv
import math
import os
import random
from collections import defaultdict

from stage_a_queues import (
    main as stage_a_main,
    to_float, to_market_value, LEVEL_OF_ASSESSMENT,
    OUTPUT_DIR, DATA_DIR
)


def compute_outcome_1(pop, outcome_sales, queues, threshold_pct, strategies,
                      budgets, designs):
    """Outcome 1: Risk identification (model value vs sale price).

    Using mailed value as proxy for model value.
    Manuscript: Section 5.1, Table 2, Figure 1.
    """
    print("\n=== OUTCOME 1: Risk Identification ===")

    # Compute gaps for all outcome sales
    sale_gaps = {}
    for s in outcome_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        if pin not in pop or not price or price <= 0:
            continue
        model_val = pop[pin]['mailed_market']  # proxy
        if not model_val or model_val <= 0:
            continue
        pct_gap = abs((model_val - price) / price) * 100
        dollar_gap = abs(model_val - price)
        direction = 'over' if model_val > price else 'under'
        sale_gaps[pin] = {
            'price': price,
            'model_val': model_val,
            'pct_gap': pct_gap,
            'dollar_gap': dollar_gap,
            'direction': direction,
            'high_discrepancy': pct_gap >= threshold_pct,
        }

    n_sales = len(sale_gaps)
    n_high = sum(1 for g in sale_gaps.values() if g['high_discrepancy'])
    base_rate = n_high / n_sales * 100 if n_sales > 0 else 0

    print(f"\nOutcome sales with gaps: {n_sales} (manuscript: 5,775)")
    print(f"High-discrepancy (>= {threshold_pct:.2f}%): {n_high} ({base_rate:.1f}%)")
    print(f"  (Manuscript: 697 of 5,775 = 12.1% at 47.29%)")

    # Evaluate each strategy
    results = []
    for strat in strategies:
        for pct in budgets:
            for design in designs:
                key = (strat, pct, design)
                selected = queues[key]

                # Selected parcels that sold
                selected_sold = set(pin for pin in sale_gaps if pin in selected)
                n_selected_sold = len(selected_sold)

                if n_selected_sold == 0:
                    continue

                # Precision
                n_selected_high = sum(1 for pin in selected_sold
                                     if sale_gaps[pin]['high_discrepancy'])
                precision = n_selected_high / n_selected_sold * 100

                # Recall
                recall = n_selected_high / n_high * 100 if n_high > 0 else 0

                # Mean gaps
                mean_pct = sum(sale_gaps[pin]['pct_gap'] for pin in selected_sold) / n_selected_sold
                mean_dollar = sum(sale_gaps[pin]['dollar_gap'] for pin in selected_sold) / n_selected_sold

                # Hypergeometric test (exact conditional)
                p_value = hypergeometric_test(
                    n_sales, n_high, n_selected_sold, n_selected_high
                )

                results.append({
                    'strategy': strat,
                    'budget_pct': pct,
                    'design': design,
                    'n_selected_sold': n_selected_sold,
                    'n_selected_high': n_selected_high,
                    'precision': precision,
                    'recall': recall,
                    'mean_pct_gap': mean_pct,
                    'mean_dollar_gap': mean_dollar,
                    'p_value': p_value,
                    'base_rate': base_rate,
                })

    # Print Table 2 equivalent (countywide)
    print(f"\n--- Table 2 equivalent: Outcome 1 precision (%), countywide ---")
    print(f"{'Strategy':<30} {'5%':>8} {'15%':>8} {'25%':>8}")
    print("-" * 60)
    for strat in strategies:
        row = []
        for pct in sorted(budgets):
            match = [r for r in results
                     if r['strategy'] == strat and r['budget_pct'] == pct
                     and r['design'] == 'countywide']
            if match:
                prec = match[0]['precision']
                p = match[0]['p_value']
                label = f"{prec:.1f}"
                if p < 0.05:
                    label += "*"
                row.append(label)
            else:
                row.append("—")
        print(f"{strat:<30} {row[0]:>8} {row[1]:>8} {row[2]:>8}")
    print(f"{'Random (expected)':<30} {base_rate:>8.1f} {base_rate:>8.1f} {base_rate:>8.1f}")

    # Random simulation
    print(f"\nRandom simulation (1,000 draws):")
    for pct in sorted(budgets):
        budget_n = budgets[pct]
        precisions = []
        all_pins = list(sale_gaps.keys())
        for _ in range(1000):
            drawn = set(random.sample(all_pins, min(budget_n, len(all_pins))))
            drawn_sold = drawn & set(sale_gaps.keys())
            if drawn_sold:
                n_h = sum(1 for p in drawn_sold if sale_gaps[p]['high_discrepancy'])
                precisions.append(n_h / len(drawn_sold) * 100)
        precisions.sort()
        p5 = precisions[int(len(precisions) * 0.025)]
        p95 = precisions[int(len(precisions) * 0.975)]
        mean_p = sum(precisions) / len(precisions)
        print(f"  {int(pct*100)}%: mean={mean_p:.1f}%, 95% CI=[{p5:.1f}%, {p95:.1f}%]")

    return results, sale_gaps


def compute_outcome_2(pop, outcome_sales, queues, threshold_pct, strategies,
                      budgets, designs):
    """Outcome 2: Assessment accuracy (mailed value vs sale price).

    Manuscript: Section 5.5.
    """
    print("\n=== OUTCOME 2: Assessment Accuracy (Mailed Values) ===")

    sale_gaps = {}
    for s in outcome_sales:
        pin = s['pin']
        price = to_float(s.get('sale_price'))
        if pin not in pop or not price or price <= 0:
            continue
        mailed_market = pop[pin]['mailed_market']
        if not mailed_market or mailed_market <= 0:
            continue
        pct_gap = abs((mailed_market - price) / price) * 100
        sale_gaps[pin] = {
            'price': price,
            'mailed_market': mailed_market,
            'pct_gap': pct_gap,
            'high_discrepancy': pct_gap >= threshold_pct,
            'ratio': mailed_market / price,
        }

    n_sales = len(sale_gaps)
    n_high = sum(1 for g in sale_gaps.values() if g['high_discrepancy'])
    base_rate = n_high / n_sales * 100 if n_sales > 0 else 0

    print(f"Sales with mailed value gaps: {n_sales}")
    print(f"High-discrepancy: {n_high} ({base_rate:.1f}%)")
    print(f"  (Manuscript base rate: 12.2%)")

    # Ratio study statistics
    ratios = [g['ratio'] for g in sale_gaps.values()]
    ratios.sort()
    median_ratio = ratios[len(ratios) // 2]
    mean_ratio = sum(ratios) / len(ratios)

    # COD (Coefficient of Dispersion)
    abs_devs = [abs(r - median_ratio) for r in ratios]
    cod = (sum(abs_devs) / len(abs_devs)) / median_ratio * 100

    # PRD (Price-Related Differential)
    weighted_mean = sum(g['mailed_market'] for g in sale_gaps.values()) / sum(g['price'] for g in sale_gaps.values())
    prd = mean_ratio / weighted_mean

    print(f"\nRatio study (all outcome sales):")
    print(f"  Median ratio: {median_ratio:.3f}")
    print(f"  Mean ratio: {mean_ratio:.3f}")
    print(f"  COD: {cod:.1f} (IAAO standard: <15)")
    print(f"  PRD: {prd:.3f} (IAAO range: 0.98-1.03)")

    # Evaluate strategies
    results = []
    for strat in strategies:
        for pct in budgets:
            for design in designs:
                key = (strat, pct, design)
                selected = queues[key]
                selected_sold = set(pin for pin in sale_gaps if pin in selected)
                n_ss = len(selected_sold)
                if n_ss == 0:
                    continue
                n_sh = sum(1 for pin in selected_sold if sale_gaps[pin]['high_discrepancy'])
                precision = n_sh / n_ss * 100
                p_value = hypergeometric_test(n_sales, n_high, n_ss, n_sh)

                # COD for selected
                sel_ratios = [sale_gaps[pin]['ratio'] for pin in selected_sold]
                sel_ratios.sort()
                sel_median = sel_ratios[len(sel_ratios) // 2]
                sel_abs_devs = [abs(r - sel_median) for r in sel_ratios]
                sel_cod = (sum(sel_abs_devs) / len(sel_abs_devs)) / sel_median * 100

                results.append({
                    'strategy': strat, 'budget_pct': pct, 'design': design,
                    'n_selected_sold': n_ss, 'precision': precision,
                    'p_value': p_value, 'cod': sel_cod,
                })

    print(f"\n--- Outcome 2 precision (%), countywide ---")
    print(f"{'Strategy':<30} {'5%':>8} {'15%':>8} {'25%':>8}")
    print("-" * 60)
    for strat in strategies:
        row = []
        for pct in sorted(budgets):
            match = [r for r in results
                     if r['strategy'] == strat and r['budget_pct'] == pct
                     and r['design'] == 'countywide']
            if match:
                prec = match[0]['precision']
                row.append(f"{prec:.1f}")
            else:
                row.append("—")
        print(f"{strat:<30} {row[0]:>8} {row[1]:>8} {row[2]:>8}")
    print(f"{'Random (expected)':<30} {base_rate:>8.1f} {base_rate:>8.1f} {base_rate:>8.1f}")

    return results, sale_gaps


def compute_outcome_3(pop, outcome_sales, appeals_data):
    """Outcome 3: Review effectiveness (model vs mailed, appeals).

    Manuscript: Section 5.6.
    """
    print("\n=== OUTCOME 3: Review Effectiveness ===")

    # Model vs mailed value differences
    n_changed = 0
    n_total = 0
    changes = []

    for pin, p in pop.items():
        mailed = p.get('mailed_market')
        # With proxy values, model = mailed, so we can't compute this
        # This outcome requires actual model values
        n_total += 1

    print("NOTE: Outcome 3 (model vs mailed comparison) requires actual model values.")
    print("With mailed values as proxy, model = mailed, so the difference is zero.")
    print("This outcome will be computed when model values become available.")

    # Appeals analysis
    print("\nAppeals analysis:")
    if appeals_data:
        # Count appeal changes
        appeal_pins = set()
        changed_pins = set()
        for a in appeals_data:
            pin = a.get('pin', '')
            if pin in pop:
                appeal_pins.add(pin)
                status = a.get('status', '').lower()
                change = to_float(a.get('change'))
                if change and change != 0:
                    changed_pins.add(pin)

        print(f"  Parcels with appeals: {len(appeal_pins)}")
        print(f"  Parcels with value changes from appeals: {len(changed_pins)}")
        print(f"  (Manuscript: 7,211 of 179,040 = 4.0%)")
    else:
        print("  No appeals data loaded.")


def hypergeometric_test(N, K, n, k):
    """One-sided hypergeometric test: P(X >= k).

    N = total sales, K = total high-discrepancy, n = selected sold, k = selected high.
    """
    # Using the exact computation with log-factorials
    if k <= 0 or n <= 0 or K <= 0:
        return 1.0

    # P(X >= k) = sum_{i=k}^{min(n,K)} C(K,i)*C(N-K,n-i) / C(N,n)
    log_denom = log_comb(N, n)

    p_value = 0.0
    for i in range(k, min(n, K) + 1):
        log_num = log_comb(K, i) + log_comb(N - K, n - i)
        p_value += math.exp(log_num - log_denom)

    return min(p_value, 1.0)


def log_comb(n, k):
    """Log of C(n, k) using log-gamma."""
    if k < 0 or k > n:
        return float('-inf')
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def holm_adjustment(p_values):
    """Apply Holm-Bonferroni adjustment to list of (label, p_value) tuples."""
    sorted_pvals = sorted(p_values, key=lambda x: x[1])
    n = len(sorted_pvals)
    adjusted = []
    for i, (label, p) in enumerate(sorted_pvals):
        adj_p = min(p * (n - i), 1.0)
        adjusted.append((label, p, adj_p))
    return adjusted


def neighbourhood_bootstrap(sale_gaps, pop, queues, strategies, budgets,
                           n_replicates=1000):
    """Neighbourhood bootstrap (1,000 replicates, cluster by neighbourhood).

    Manuscript: Section 4.4.
    """
    print("\n=== Neighbourhood Bootstrap ===")

    # Group sales by neighbourhood
    nbhd_sales = defaultdict(list)
    for pin, gap in sale_gaps.items():
        if pin in pop:
            nbhd_key = (pop[pin]['township_code'], pop[pin]['nbhd'])
            nbhd_sales[nbhd_key].append(pin)

    nbhds_with_sales = list(nbhd_sales.keys())
    print(f"Neighbourhoods with sales: {len(nbhds_with_sales)} (manuscript: 238)")

    # For each strategy/budget/design, bootstrap precision
    boot_results = {}
    design = 'countywide'

    for strat in strategies:
        for pct in budgets:
            key = (strat, pct, design)
            selected = queues[key]

            precisions = []
            for _ in range(n_replicates):
                # Resample neighbourhoods with replacement
                resampled = random.choices(nbhds_with_sales, k=len(nbhds_with_sales))
                boot_pins = []
                for nbhd in resampled:
                    boot_pins.extend(nbhd_sales[nbhd])

                # Compute precision on resampled sales
                n_sel = sum(1 for p in boot_pins if p in selected)
                n_sel_high = sum(1 for p in boot_pins
                                if p in selected and sale_gaps[p]['high_discrepancy'])
                if n_sel > 0:
                    precisions.append(n_sel_high / n_sel * 100)

            if precisions:
                precisions.sort()
                lo = precisions[int(len(precisions) * 0.025)]
                hi = precisions[int(len(precisions) * 0.975)]
                mean_p = sum(precisions) / len(precisions)
                boot_results[(strat, pct)] = {
                    'mean': mean_p, 'lo': lo, 'hi': hi
                }

    print(f"\nBootstrap 95% CIs (countywide, {n_replicates} replicates):")
    print(f"{'Strategy':<30} {'Budget':>6} {'Mean':>8} {'95% CI':>18}")
    print("-" * 65)
    for strat in strategies:
        for pct in sorted(budgets):
            key = (strat, pct)
            if key in boot_results:
                r = boot_results[key]
                print(f"{strat:<30} {int(pct*100):>5}% {r['mean']:>7.1f}  [{r['lo']:>6.1f}, {r['hi']:>6.1f}]")

    return boot_results


def apply_verdict_rule(hyper_results, boot_results, strategies, budgets, base_rate):
    """Apply verdict rule: better/worse only when both tests agree.

    Manuscript: Section 4.4.
    """
    print("\n=== Verdict Rule (Holm-adjusted test + bootstrap) ===")

    # Collect all p-values for Holm adjustment
    all_pvals = []
    for r in hyper_results:
        if r['design'] == 'countywide':
            label = f"{r['strategy']}_{int(r['budget_pct']*100)}"
            all_pvals.append((label, r['p_value']))

    adjusted = holm_adjustment(all_pvals)
    holm_map = {label: adj_p for label, _, adj_p in adjusted}

    print(f"\n{'Strategy':<30} {'Budget':>6} {'Precision':>10} {'Holm p':>10} {'Boot CI':>18} {'Verdict':>12}")
    print("-" * 100)

    for strat in strategies:
        for pct in sorted(budgets):
            label = f"{strat}_{int(pct*100)}"

            # Find hyper result
            match = [r for r in hyper_results
                     if r['strategy'] == strat and r['budget_pct'] == pct
                     and r['design'] == 'countywide']
            if not match:
                continue
            r = match[0]

            holm_p = holm_map.get(label, 1.0)
            boot = boot_results.get((strat, pct))

            # Verdict
            test_better = holm_p < 0.05 and r['precision'] > base_rate
            test_worse = holm_p < 0.05 and r['precision'] < base_rate

            if boot:
                boot_above = boot['lo'] > base_rate
                boot_below = boot['hi'] < base_rate

                if test_better and boot_above:
                    verdict = "BETTER"
                elif test_worse and boot_below:
                    verdict = "WORSE"
                else:
                    verdict = "not dist."

                ci_str = f"[{boot['lo']:.1f}, {boot['hi']:.1f}]"
            else:
                verdict = "no boot"
                ci_str = "—"

            print(f"{strat:<30} {int(pct*100):>5}% {r['precision']:>9.1f}% {holm_p:>10.4f} {ci_str:>18} {verdict:>12}")


def main():
    # Run Stage A first
    pop, all_signals, queues, held_out, outcome_sales, threshold_pct, threshold_dollar = stage_a_main()

    strategies = ['value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
                  'low_comparable_support', 'stage_disagreement', 'combined',
                  'learned', 'lowest_value']
    budgets = {0.05: round(len(pop) * 0.05),
               0.15: round(len(pop) * 0.15),
               0.25: round(len(pop) * 0.25)}
    designs = ['countywide', 'township_proportional']

    print("\n" + "=" * 70)
    print("TRACE-HR 2026 — Stage B: Outcome Evaluation")
    print("=" * 70)

    # Outcome 1
    results_o1, sale_gaps_o1 = compute_outcome_1(
        pop, outcome_sales, queues, threshold_pct, strategies, budgets, designs
    )

    # Outcome 2 (mailed values - same as O1 when using mailed proxy)
    # With mailed proxy, O1 and O2 are the same. Note this.
    print("\n" + "-" * 70)
    print("NOTE: With mailed values as proxy, Outcome 1 and Outcome 2 are identical.")
    print("When model values are available, Outcome 1 will use model values")
    print("and Outcome 2 will use mailed values, producing different results.")
    print("-" * 70)

    # Outcome 3
    appeals = []
    appeals_path = os.path.join(DATA_DIR, 'appeals_2026.csv')
    if os.path.exists(appeals_path):
        appeals = list(csv.DictReader(open(appeals_path)))
    compute_outcome_3(pop, outcome_sales, appeals)

    # Bootstrap
    boot_results = neighbourhood_bootstrap(
        sale_gaps_o1, pop, queues, strategies, budgets
    )

    # Apply verdict rule
    base_rate = sum(1 for g in sale_gaps_o1.values() if g['high_discrepancy']) / len(sale_gaps_o1) * 100
    apply_verdict_rule(results_o1, boot_results, strategies, budgets, base_rate)

    # Save all results
    results_path = os.path.join(OUTPUT_DIR, 'stage_b_results.csv')
    with open(results_path, 'w', newline='') as f:
        if results_o1:
            w = csv.DictWriter(f, fieldnames=results_o1[0].keys())
            w.writeheader()
            w.writerows(results_o1)
    print(f"\nResults saved to {results_path}")

    print("\n" + "=" * 70)
    print("Stage B complete.")
    print("=" * 70)

    return results_o1, sale_gaps_o1, boot_results


if __name__ == '__main__':
    random.seed(42)  # reproducibility
    main()
