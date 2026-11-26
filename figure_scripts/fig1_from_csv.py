"""Figure 1 from results/fig1_signals_data.csv (gap-free 48-h periods written by fig1_extract_gapfree_colab.py)."""
import sys, pandas as pd, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
d = pd.read_csv(sys.argv[1] if len(sys.argv) > 1 else 'results/fig1_signals_data.csv')
plt.rcParams.update({'font.family': 'Liberation Serif', 'mathtext.fontset': 'stix', 'font.size': 9.5, 'axes.linewidth': 0.8})
hs = sorted(d.house.unique())
fig, axes = plt.subplots(len(hs), 1, figsize=(6.9, 6.0), sharex=True)
for ax, h in zip(axes, hs):
    g = d[d.house == h]
    ax.plot(g.t_h, g.aggregate_W / 1000, color='#2171B5', lw=0.7)                # aggregate: blue line
    ax.plot(g.t_h, g.kettle_W / 1000, color='#D55E00', lw=1.1)                   # kettle in vermilion on top
    ax.set_ylabel('Power (kW)', fontsize=9); ax.tick_params(labelsize=9)
    ax.set_title(f'House {h}', loc='left', fontsize=9.5, fontweight='bold', pad=2)
    ax.set_ylim(bottom=0); ax.spines[['top', 'right']].set_visible(False)
axes[0].legend([Line2D([], [], color='#2171B5', lw=1.4), Line2D([], [], color='#D55E00', lw=1.6)], ['Aggregate', 'Kettle'],
               loc='lower right', fontsize=9, frameon=False, ncol=2, bbox_to_anchor=(1.0, 0.98), borderaxespad=0)
axes[-1].set_xlabel('Time (h)', fontsize=9.5); axes[-1].set_xlim(0, 48)
fig.tight_layout(h_pad=0.6)
fig.savefig('fig1_signals.png', dpi=600); fig.savefig('fig1_signals.pdf')
