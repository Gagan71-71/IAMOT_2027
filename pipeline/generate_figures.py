"""
TRACE-HR 2026 — Generate publication-quality Figures 1–3.

Springer LNCS style: single-column width ~12cm, grayscale-safe.
"""

import json
import os
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'output')

# Style
plt.rcParams.update({
    'font.family': 'serif',
    'font.size': 8,
    'axes.labelsize': 8.5,
    'axes.titlesize': 8.5,
    'xtick.labelsize': 7.5,
    'ytick.labelsize': 7.5,
    'legend.fontsize': 7,
    'figure.dpi': 300,
    'savefig.dpi': 300,
    'savefig.bbox': 'tight',
    'axes.spines.top': False,
    'axes.spines.right': False,
})

STRATEGY_LABELS = {
    'value_change': 'Value change',
    'parcel_sale_gap': 'Parcel sale gap',
    'neighbourhood_sale_gap': 'Neighbourhood gap',
    'low_comparable_support': 'Low comp. support',
    'stage_disagreement': 'Stage disagreement',
    'combined': 'Combined (lagged)',
    'learned': 'Learned model',
    'lowest_value': 'Lowest value (bench.)',
}

STRATEGY_ORDER = [
    'value_change', 'parcel_sale_gap', 'neighbourhood_sale_gap',
    'low_comparable_support', 'stage_disagreement', 'combined',
    'learned', 'lowest_value'
]

# Grayscale-safe markers and line styles
MARKERS = ['o', 's', '^', 'v', 'D', 'P', 'X', '*']
LINESTYLES = ['-', '--', '-.', ':', '-', '--', '-.', ':']
COLORS = ['#1a1a1a', '#3d3d3d', '#5c5c5c', '#7a7a7a',
          '#1a1a1a', '#3d3d3d', '#5c5c5c', '#7a7a7a']


def load_data():
    with open(os.path.join(OUTPUT_DIR, 'figure_data.json')) as f:
        return json.load(f)


def figure_1_precision(data):
    """Figure 1: Precision by budget for each strategy (countywide)."""
    fig, ax = plt.subplots(figsize=(4.1, 3.0))

    prec_data = data['figure_1_precision']
    budgets = ['5%', '15%', '25%']
    x = np.arange(len(budgets))

    for i, strat in enumerate(STRATEGY_ORDER):
        if strat not in prec_data:
            continue
        vals = [prec_data[strat].get(b, {}).get('precision', 0) for b in budgets]
        ax.plot(x, vals, marker=MARKERS[i], linestyle=LINESTYLES[i],
                color=COLORS[i], label=STRATEGY_LABELS[strat],
                markersize=5, linewidth=1.2)

    # Base rate from pipeline diagnostics (mailed-value proxy: 6.3%)
    base_rate = 6.3
    ax.axhline(y=base_rate, color='gray', linestyle='--', linewidth=0.8,
               label=f'Random ({base_rate:.1f}%)')

    ax.set_xticks(x)
    ax.set_xticklabels(budgets)
    ax.set_xlabel('Review budget (% of population)')
    ax.set_ylabel('Precision (%)')
    ax.set_title('Outcome 1: Share of selected sold parcels with high discrepancy')
    ax.legend(loc='upper center', frameon=False, ncol=3, columnspacing=1.0, handlelength=2.2)
    ax.set_ylim(0, 36)  # headroom so the legend does not overlap any line
    ax.set_yticks([0, 5, 10, 15, 20, 25])
    ax.spines['left'].set_bounds(0, 25)

    path = os.path.join(OUTPUT_DIR, 'figure_1_precision.pdf')
    fig.savefig(path)
    path_png = os.path.join(OUTPUT_DIR, 'figure_1_precision.png')
    fig.savefig(path_png)
    plt.close(fig)
    print(f"Figure 1 saved: {path}")
    return path


def figure_2_bootstrap(data):
    """Figure 2: Bootstrap 95% CIs for precision (countywide, 15% budget)."""
    fig, ax = plt.subplots(figsize=(4.1, 2.6))

    boot_data = data['figure_2_bootstrap']
    budget = '15%'

    strats = [s for s in STRATEGY_ORDER if s in boot_data and budget in boot_data[s]]
    y_pos = np.arange(len(strats))

    means = [boot_data[s][budget]['mean'] for s in strats]
    los = [boot_data[s][budget]['lo'] for s in strats]
    his = [boot_data[s][budget]['hi'] for s in strats]

    errors = [[m - lo for m, lo in zip(means, los)],
              [hi - m for m, hi in zip(means, his)]]

    ax.errorbar(means, y_pos, xerr=errors, fmt='ko', markersize=4,
                capsize=3, linewidth=1, elinewidth=0.8)

    # Base rate from pipeline diagnostics
    base_rate = 6.3
    ax.axvline(x=base_rate, color='gray', linestyle='--', linewidth=0.8,
               label=f'Random ({base_rate:.1f}%)')

    ax.set_yticks(y_pos)
    ax.set_yticklabels([STRATEGY_LABELS[s] for s in strats])
    ax.set_xlabel('Precision (%), 15% budget')
    ax.set_title('Bootstrap 95% confidence intervals (1,000 replicates)')
    ax.invert_yaxis()
    if base_rate:
        ax.legend(loc='center right', frameon=True)

    path = os.path.join(OUTPUT_DIR, 'figure_2_bootstrap_ci.pdf')
    fig.savefig(path)
    path_png = os.path.join(OUTPUT_DIR, 'figure_2_bootstrap_ci.png')
    fig.savefig(path_png)
    plt.close(fig)
    print(f"Figure 2 saved: {path}")
    return path


def figure_3_strategy_heatmap(data):
    """Figure 3: Strategy × budget verdict heatmap."""
    fig, ax = plt.subplots(figsize=(4.1, 3.5))

    prec_data = data['figure_1_precision']
    boot_data = data['figure_2_bootstrap']
    budgets = ['5%', '15%', '25%']

    base_rate = 6.3  # pipeline base rate (mailed-value proxy)

    # Build precision matrix
    matrix = []
    labels = []
    for strat in STRATEGY_ORDER:
        if strat not in prec_data:
            continue
        row = []
        for b in budgets:
            if b in prec_data[strat]:
                p = prec_data[strat][b]['precision']
                row.append(p)
            else:
                row.append(0)
        matrix.append(row)
        labels.append(STRATEGY_LABELS[strat])

    matrix = np.array(matrix)

    im = ax.imshow(matrix, cmap='Greys', aspect='auto', vmin=0)

    ax.set_xticks(np.arange(len(budgets)))
    ax.set_xticklabels(budgets)
    ax.set_yticks(np.arange(len(labels)))
    ax.set_yticklabels(labels)
    ax.set_xlabel('Review budget')
    ax.set_title('Precision (%) by strategy and budget')

    # Annotate cells
    for i in range(len(labels)):
        for j in range(len(budgets)):
            val = matrix[i, j]
            color = 'white' if val > matrix.max() * 0.6 else 'black'
            ax.text(j, i, f'{val:.1f}', ha='center', va='center',
                    color=color, fontsize=7.5)

    cbar = fig.colorbar(im, ax=ax, shrink=0.8)
    cbar.set_label('Precision (%)')

    path = os.path.join(OUTPUT_DIR, 'figure_3_heatmap.pdf')
    fig.savefig(path)
    path_png = os.path.join(OUTPUT_DIR, 'figure_3_heatmap.png')
    fig.savefig(path_png)
    plt.close(fig)
    print(f"Figure 3 saved: {path}")
    return path


def main():
    data = load_data()
    figure_1_precision(data)
    figure_2_bootstrap(data)
    figure_3_strategy_heatmap(data)
    print("\nAll figures generated.")


if __name__ == '__main__':
    main()
