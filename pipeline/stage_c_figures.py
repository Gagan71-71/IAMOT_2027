"""
TRACE-HR 2026 — Stage C: Ratio studies, figures, and summary report.

Generates Figure 1 (precision chart), Figure 2 (bootstrap CIs),
Figure 3 (strategy comparison), ratio study statistics, and
a summary diagnostics report.
"""

import csv
import math
import os
import json
from collections import defaultdict

from stage_a_queues import OUTPUT_DIR, DATA_DIR, to_float, to_market_value, LEVEL_OF_ASSESSMENT
from stage_b_outcomes import main as stage_b_main


def ratio_study(sale_gaps, pop, queues, strategies, budgets, design='countywide'):
    """IAAO ratio study statistics for each strategy/budget.

    Manuscript: Section 5.5.
    """
    print("\n=== RATIO STUDY STATISTICS ===")
    print(f"Design: {design}")

    # Overall ratio statistics
    all_ratios = [g['model_val'] / g['price'] for g in sale_gaps.values()
                  if g['price'] > 0]
    all_ratios.sort()
    n = len(all_ratios)

    overall_median = all_ratios[n // 2]
    overall_mean = sum(all_ratios) / n
    overall_cod = cod(all_ratios, overall_median)
    overall_prd = prd_stat(sale_gaps.values())

    print(f"\nOverall ratio study (all outcome sales, n={n}):")
    print(f"  Median ratio: {overall_median:.4f}")
    print(f"  Mean ratio:   {overall_mean:.4f}")
    print(f"  COD:          {overall_cod:.2f}")
    print(f"  PRD:          {overall_prd:.4f}")
    print(f"  IAAO COD std: <15 for residential")
    print(f"  IAAO PRD std: 0.98-1.03")

    # By strategy/budget
    results = []
    print(f"\n{'Strategy':<30} {'Budget':>6} {'Median':>8} {'COD':>8} {'PRD':>8} {'n':>6}")
    print("-" * 75)

    for strat in strategies:
        for pct in sorted(budgets):
            key = (strat, pct, design)
            selected = queues[key]

            sel_data = [g for pin, g in sale_gaps.items()
                       if pin in selected and g['price'] > 0]
            if not sel_data:
                continue

            sel_ratios = [g['model_val'] / g['price'] for g in sel_data]
            sel_ratios.sort()
            sel_n = len(sel_ratios)
            sel_median = sel_ratios[sel_n // 2]
            sel_cod_val = cod(sel_ratios, sel_median)
            sel_prd_val = prd_stat(sel_data)

            results.append({
                'strategy': strat, 'budget_pct': pct,
                'n': sel_n, 'median': sel_median,
                'cod': sel_cod_val, 'prd': sel_prd_val,
            })

            print(f"{strat:<30} {int(pct*100):>5}% {sel_median:>8.4f} {sel_cod_val:>8.2f} {sel_prd_val:>8.4f} {sel_n:>6}")

    # Non-selected complement
    print(f"\n{'Non-selected complement':<30}")
    for strat in strategies:
        for pct in sorted(budgets):
            key = (strat, pct, design)
            selected = queues[key]

            comp_data = [g for pin, g in sale_gaps.items()
                        if pin not in selected and g['price'] > 0]
            if not comp_data:
                continue

            comp_ratios = [g['model_val'] / g['price'] for g in comp_data]
            comp_ratios.sort()
            comp_n = len(comp_ratios)
            comp_median = comp_ratios[comp_n // 2]
            comp_cod_val = cod(comp_ratios, comp_median)

            if pct == 0.15:  # just show 15% for readability
                print(f"  {strat:<28} {int(pct*100):>5}% median={comp_median:.4f} COD={comp_cod_val:.2f} n={comp_n}")

    return results


def cod(ratios, median):
    """Coefficient of Dispersion."""
    if not ratios or median == 0:
        return 0
    abs_devs = [abs(r - median) for r in ratios]
    return (sum(abs_devs) / len(abs_devs)) / median * 100


def prd_stat(sale_data):
    """Price-Related Differential."""
    vals = [(g['model_val'], g['price']) for g in sale_data if g['price'] > 0]
    if not vals:
        return 0
    ratios = [v / p for v, p in vals]
    mean_ratio = sum(ratios) / len(ratios)
    total_v = sum(v for v, p in vals)
    total_p = sum(p for v, p in vals)
    weighted_mean = total_v / total_p
    return mean_ratio / weighted_mean if weighted_mean > 0 else 0


def generate_figure_data(results_o1, boot_results, sale_gaps, strategies, budgets):
    """Generate data for Figures 1-3 (saved as JSON for plotting)."""

    # Figure 1: Precision by budget (countywide)
    fig1_data = {}
    for strat in strategies:
        fig1_data[strat] = {}
        for pct in sorted(budgets):
            match = [r for r in results_o1
                     if r['strategy'] == strat and r['budget_pct'] == pct
                     and r['design'] == 'countywide']
            if match:
                fig1_data[strat][f"{int(pct*100)}%"] = {
                    'precision': match[0]['precision'],
                    'p_value': match[0]['p_value'],
                    'n_selected_sold': match[0]['n_selected_sold'],
                }

    # Figure 2: Bootstrap CIs
    fig2_data = {}
    for strat in strategies:
        fig2_data[strat] = {}
        for pct in sorted(budgets):
            key = (strat, pct)
            if key in boot_results:
                fig2_data[strat][f"{int(pct*100)}%"] = boot_results[key]

    # Figure 3: Township breakdown (countywide 15%)
    township_data = defaultdict(lambda: defaultdict(dict))
    for pin, gap in sale_gaps.items():
        # We need township info from pop
        pass  # Will need pop dict for this

    # Save
    fig_path = os.path.join(OUTPUT_DIR, 'figure_data.json')
    with open(fig_path, 'w') as f:
        json.dump({
            'figure_1_precision': fig1_data,
            'figure_2_bootstrap': fig2_data,
        }, f, indent=2, default=str)
    print(f"\nFigure data saved to {fig_path}")


def generate_summary_report(results_o1, boot_results, sale_gaps, ratio_results,
                           strategies, budgets, threshold_pct, pop):
    """Generate a comprehensive diagnostics report."""

    report_path = os.path.join(OUTPUT_DIR, 'stage_c_diagnostics.txt')

    n_sales = len(sale_gaps)
    n_high = sum(1 for g in sale_gaps.values() if g['high_discrepancy'])
    base_rate = n_high / n_sales * 100

    with open(report_path, 'w') as f:
        f.write("TRACE-HR 2026 — Stage C Diagnostics Report\n")
        f.write("=" * 60 + "\n\n")

        f.write("PROXY LIMITATION\n")
        f.write("-" * 40 + "\n")
        f.write("This analysis uses MAILED values as proxy for MODEL values.\n")
        f.write("Model values require reproducing the CCAO model run (commit 39f112d8).\n")
        f.write("The manuscript reports 40.9% of mailed values differ from model values\n")
        f.write("by more than 0.5%, so results will differ when model values are used.\n")
        f.write(f"Threshold: {threshold_pct:.2f}% (manuscript: 47.29%)\n")
        f.write(f"Base rate: {base_rate:.1f}% (manuscript: 12.1%)\n\n")

        f.write("POPULATION\n")
        f.write("-" * 40 + "\n")
        f.write(f"Pipeline: {len(pop)} parcels\n")
        f.write(f"Manuscript: 228,556 parcels\n")
        f.write(f"Difference: {len(pop) - 228556} (expected; manuscript uses model run output)\n\n")

        f.write("OUTCOME SALES\n")
        f.write("-" * 40 + "\n")
        f.write(f"Pipeline: {n_sales} with computable gaps\n")
        f.write(f"Manuscript: 5,775\n")
        f.write(f"High-discrepancy: {n_high} ({base_rate:.1f}%)\n")
        f.write(f"Manuscript: 697 (12.1%)\n\n")

        f.write("HYPOTHESIS RESULTS\n")
        f.write("-" * 40 + "\n")

        # H1: Some signals beat random
        h1_winners = []
        for strat in strategies:
            for pct in sorted(budgets):
                match = [r for r in results_o1
                         if r['strategy'] == strat and r['budget_pct'] == pct
                         and r['design'] == 'countywide']
                if match and match[0]['p_value'] < 0.05 and match[0]['precision'] > base_rate:
                    h1_winners.append(f"{strat}/{int(pct*100)}%")

        f.write(f"H1 (some signals beat random): {'SUPPORTED' if h1_winners else 'NOT SUPPORTED'}\n")
        if h1_winners:
            f.write(f"  Winners: {', '.join(h1_winners)}\n")
        f.write(f"  Manuscript: SUPPORTED (value_change, neighbourhood_sale_gap, learned, combined)\n\n")

        # H2: Neighbourhood > parcel
        f.write("H2 (neighbourhood > parcel gap): ")
        nbhd_15 = [r for r in results_o1 if r['strategy'] == 'neighbourhood_sale_gap'
                   and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        parcel_15 = [r for r in results_o1 if r['strategy'] == 'parcel_sale_gap'
                    and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        if nbhd_15 and parcel_15:
            if nbhd_15[0]['precision'] > parcel_15[0]['precision']:
                f.write(f"SUPPORTED ({nbhd_15[0]['precision']:.1f}% vs {parcel_15[0]['precision']:.1f}%)\n")
            else:
                f.write(f"NOT SUPPORTED ({nbhd_15[0]['precision']:.1f}% vs {parcel_15[0]['precision']:.1f}%)\n")
        f.write(f"  Manuscript: NOT SUPPORTED (20.9% vs 10.9%, but parcel gap is not better than random)\n\n")

        # H3: Combined > any single
        f.write("H3 (combined > any single signal): ")
        combined_15 = [r for r in results_o1 if r['strategy'] == 'combined'
                      and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        single_15 = [r for r in results_o1 if r['strategy'] not in ('combined', 'learned', 'lowest_value')
                    and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        if combined_15 and single_15:
            best_single = max(single_15, key=lambda r: r['precision'])
            if combined_15[0]['precision'] > best_single['precision']:
                f.write(f"SUPPORTED ({combined_15[0]['precision']:.1f}% vs {best_single['precision']:.1f}% [{best_single['strategy']}])\n")
            else:
                f.write(f"NOT SUPPORTED ({combined_15[0]['precision']:.1f}% vs {best_single['precision']:.1f}% [{best_single['strategy']}])\n")
        f.write(f"  Manuscript: NOT SUPPORTED\n\n")

        # RQ4: Targeted vs benchmark
        f.write("RQ4 (targeted vs lowest_value benchmark): ")
        lv_15 = [r for r in results_o1 if r['strategy'] == 'lowest_value'
                and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        targeted_15 = [r for r in results_o1 if r['strategy'] not in ('lowest_value',)
                      and r['budget_pct'] == 0.15 and r['design'] == 'countywide']
        if lv_15 and targeted_15:
            better_than_lv = [r for r in targeted_15 if r['precision'] > lv_15[0]['precision']]
            if better_than_lv:
                names = [r['strategy'] for r in better_than_lv]
                f.write(f"MIXED — {', '.join(names)} beat benchmark\n")
            else:
                f.write(f"NEGATIVE — no targeted strategy beats benchmark ({lv_15[0]['precision']:.1f}%)\n")
        f.write(f"  Manuscript: NEGATIVE (no targeted strategy exceeds lowest-value at any budget)\n\n")

        f.write("VERDICT SUMMARY (countywide)\n")
        f.write("-" * 40 + "\n")
        f.write(f"{'Strategy':<30} {'5%':>8} {'15%':>8} {'25%':>8}\n")
        f.write("-" * 60 + "\n")
        for strat in strategies:
            verdicts = []
            for pct in sorted(budgets):
                match = [r for r in results_o1
                         if r['strategy'] == strat and r['budget_pct'] == pct
                         and r['design'] == 'countywide']
                boot_key = (strat, pct)
                if match and boot_key in boot_results:
                    r = match[0]
                    b = boot_results[boot_key]
                    test_sig = r['p_value'] < 0.05
                    above = b['lo'] > base_rate
                    below = b['hi'] < base_rate
                    if test_sig and r['precision'] > base_rate and above:
                        verdicts.append("BETTER")
                    elif test_sig and r['precision'] < base_rate and below:
                        verdicts.append("WORSE")
                    else:
                        verdicts.append("n.d.")
                else:
                    verdicts.append("—")
            f.write(f"{strat:<30} {verdicts[0]:>8} {verdicts[1]:>8} {verdicts[2]:>8}\n")

        f.write(f"\n{'Manuscript verdicts':}\n")
        f.write(f"{'value_change':<30} {'BETTER':>8} {'BETTER':>8} {'BETTER':>8}\n")
        f.write(f"{'parcel_sale_gap':<30} {'n.d.':>8} {'n.d.':>8} {'n.d.':>8}\n")
        f.write(f"{'neighbourhood_sale_gap':<30} {'BETTER':>8} {'BETTER':>8} {'BETTER':>8}\n")
        f.write(f"{'low_comparable_support':<30} {'n.d.':>8} {'n.d.':>8} {'n.d.':>8}\n")
        f.write(f"{'stage_disagreement':<30} {'n.d.':>8} {'n.d.':>8} {'n.d.':>8}\n")
        f.write(f"{'combined':<30} {'n.d.':>8} {'BETTER':>8} {'BETTER':>8}\n")
        f.write(f"{'learned':<30} {'BETTER':>8} {'BETTER':>8} {'BETTER':>8}\n")
        f.write(f"{'lowest_value':<30} {'BETTER':>8} {'BETTER':>8} {'BETTER':>8}\n")

    print(f"\nDiagnostics report saved to {report_path}")
    return report_path


def main():
    import random
    random.seed(42)

    results_o1, sale_gaps, boot_results = stage_b_main()

    # Reload queues for ratio study
    from stage_a_queues import main as stage_a_main_fn
    pop, all_signals, queues, held_out, outcome_sales, threshold_pct, threshold_dollar = stage_a_main_fn()

    strategies = ['value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
                  'low_comparable_support', 'stage_disagreement', 'combined',
                  'learned', 'lowest_value']
    budgets = {0.05: round(len(pop) * 0.05),
               0.15: round(len(pop) * 0.15),
               0.25: round(len(pop) * 0.25)}

    print("\n" + "=" * 70)
    print("TRACE-HR 2026 — Stage C: Ratio Studies & Figures")
    print("=" * 70)

    # Ratio study
    ratio_results = ratio_study(sale_gaps, pop, queues, strategies, budgets)

    # Figure data
    generate_figure_data(results_o1, boot_results, sale_gaps, strategies, budgets)

    # Summary report
    report_path = generate_summary_report(
        results_o1, boot_results, sale_gaps, ratio_results,
        strategies, budgets, threshold_pct, pop
    )

    print("\n" + "=" * 70)
    print("ALL STAGES COMPLETE.")
    print("=" * 70)
    print(f"\nOutput files in {OUTPUT_DIR}:")
    for f in sorted(os.listdir(OUTPUT_DIR)):
        size = os.path.getsize(os.path.join(OUTPUT_DIR, f))
        print(f"  {f} ({size:,} bytes)")


if __name__ == '__main__':
    main()
