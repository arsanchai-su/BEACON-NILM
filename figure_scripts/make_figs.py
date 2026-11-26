"""Figures 4-8 of the manuscript from the released result CSVs."""
import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
R = 'results/'  # folder with the result CSVs (run from the package root)
plt.rcParams.update({'font.family': 'Liberation Serif', 'mathtext.fontset': 'stix', 'font.size': 9.5, 'axes.labelsize': 10,
                     'xtick.labelsize': 9.5, 'ytick.labelsize': 9.5, 'legend.fontsize': 9, 'axes.linewidth': 0.8,
                     'figure.constrained_layout.use': True, 'axes.axisbelow': True})
GRID = dict(color='0.88', lw=0.6)   # light reference grid
C = {'seq2point': '#E69F00', 'transformer': '#56B4E9', 'hi_s2p': '#009E73', 'beacon': '#D55E00',
     'beacon_noSwap': '#CC79A7', 'hi_s2p_noGRL': '#0072B2'}
MK = {'seq2point': 'o', 'transformer': 's', 'hi_s2p': '^', 'beacon': 'D'}
NICE = {'seq2point': 'Seq2point', 'transformer': 'Transformer', 'hi_s2p': 'HI-S2P', 'beacon': 'BEACON',
        'beacon_noSwap': 'BEACON-noSwap', 'hi_s2p_noGRL': 'HI-S2P-noGRL'}
MAIN = ['seq2point', 'transformer', 'hi_s2p', 'beacon']
PILOT = [2, 3, 4, 5]
def save(fig, n):
    fig.savefig(f'{n}.png', dpi=600); fig.savefig(f'{n}.pdf'); plt.close(fig)

d = pd.read_csv(R + 'results_kettle.csv')
_k = ['protocol', 'fold', 'seed', 'test_house']
_off = d[(d.model == 'always_off') & (d.variant == 'clean')][_k + ['MAE']].rename(columns={'MAE': 'MAE_off'})
d = d.merge(_off, on=_k, how='left'); d['ER'] = d.MAE / d.MAE_off   # error ratio on the same windows
p2 = d[(d.protocol == 'P2_house') & (d.variant == 'clean')]
per = p2.groupby(['model', 'test_house']).ER.mean().unstack(0)
sd = p2.groupby(['model', 'test_house', 'seed']).ER.mean().groupby(['model', 'test_house']).std().unstack(0)

# Figure 4: per-house error ratio
hs = list(per.index); x = np.arange(len(hs))
fig, ax = plt.subplots(figsize=(6.9, 3.3))
for i in range(len(hs)):
    if hs[i] in PILOT: ax.axvspan(i - 0.5, i + 0.5, color='0.93', lw=0, zorder=0)   # pilot houses shaded
ax.yaxis.grid(True, **GRID)
for k, m in enumerate(MAIN):
    ax.errorbar(x + (k - 1.5) * 0.17, per[m], yerr=sd[m], fmt=MK[m], ms=4.5, mfc=C[m], mec='k', mew=0.4,
                ecolor=C[m], elinewidth=0.8, capsize=0, label=NICE[m], zorder=3)
ax.axhline(1, color='k', lw=0.8); ax.text(len(hs) - 0.55, 1.03, 'always-off', fontsize=9, ha='right', va='bottom')
ax.set_ylim(0, 1.45); ax.set_xlim(-0.5, len(hs) - 0.5)
ax.set_xticks(x); ax.set_xticklabels([f'H{h}' + ('*' if h in PILOT else '') for h in hs], fontsize=9.5)
ax.set_ylabel('Error ratio (MAE / MAE$_{\\mathrm{off}}$)'); ax.set_xlabel('Test house (* and grey band: house used in the earlier pilot)')
ax.legend(fontsize=9, ncol=4, frameon=False, loc='lower center', bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
ax.spines[['top', 'right']].set_visible(False)
save(fig, 'fig4_per_house')

# Figure 5: optimism heat map
ph = d[d.variant.isin(['clean', 'L3_denoised', 'L4_target_stats', 'L5_curated', 'L6_test_selected'])]
ph = ph.groupby(['model', 'protocol', 'variant', 'test_house'])[['ER', 'F1']].mean().reset_index()
ref = ph[(ph.protocol == 'P2_house') & (ph.variant == 'clean')].set_index(['model', 'test_house'])
sets = [('P0_random', 'clean', 'P0 random split (L1+L2)'), ('P1_chrono', 'clean', 'P1 chronological split (L2)'),
        ('P2_house', 'L3_denoised', 'L3 sub-meter-sum aggregate'), ('P2_house', 'L4_target_stats', 'L4 test-house target statistics'),
        ('P2_house', 'L5_curated', 'L5 active windows only'), ('P2_house', 'L6_test_selected', 'L6 test-set epoch selection')]
OE = np.full((len(sets), 4), np.nan); DF = np.full((len(sets), 4), np.nan)
for i, (p, v, _) in enumerate(sets):
    for j, m in enumerate(MAIN):
        s = ph[(ph.model == m) & (ph.protocol == p) & (ph.variant == v)].set_index('test_house')
        r = ref.loc[m]; hh = r.index.intersection(s.index)
        if v != 'L5_curated': OE[i, j] = 100 * (r.loc[hh].ER.mean() - s.loc[hh].ER.mean()) / r.loc[hh].ER.mean()
        DF[i, j] = (s.loc[hh].F1.mean() - r.loc[hh].F1.mean())
fig, axes = plt.subplots(2, 1, figsize=(6.9, 5.4))
for ax, M, ttl, fmt, cbl in [(axes[0], OE, '(a) Optimism (% of the P2 error ratio)', '{:+.1f}', 'Optimism (%)'), (axes[1], DF, '(b) ΔF1 vs P2', '{:+.3f}', 'ΔF1')]:
    v = np.nanmax(np.abs(M))
    im = ax.imshow(M, cmap='RdBu_r', vmin=-v, vmax=v, aspect='auto')
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            val = M[i, j]; txt = 'n/a' if not np.isfinite(val) else fmt.format(val).replace('-0.000', '0.000')
            col = 'white' if np.isfinite(val) and abs(val) > 0.6 * v else 'black'
            ax.text(j, i, txt.replace('-', '−'), ha='center', va='center', fontsize=9.5, color=col)
    ax.set_xticks(range(4)); ax.set_xticklabels([NICE[m] for m in MAIN], fontsize=9)
    ax.set_yticks(range(len(sets))); ax.set_yticklabels([s[2] for s in sets], fontsize=9)
    ax.set_title(ttl, fontsize=9.5, loc='left')
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02); cb.ax.tick_params(labelsize=9); cb.set_label(cbl, fontsize=9.5)
save(fig, 'fig5_optimism_heatmap')

# Figure 6: threshold sensitivity
fig, ax = plt.subplots(figsize=(6.9, 3.0))
ax.grid(True, **GRID)
xs = [1000, 1500, 2000]; cols = ['F1@1000', 'F1_fixed', 'F1@2000']
for m in MAIN:
    g = p2[p2.model == m].groupby('test_house')[cols].mean().mean()
    ax.plot(xs, g.values, marker=MK[m], color=C[m], mec='k', mew=0.4, lw=1.5, ms=6, label=NICE[m])
ax.set_xticks(xs); ax.set_xlim(900, 2100); ax.set_xlabel('On-power threshold (W)'); ax.set_ylabel('F1 (predicted power > threshold)')
ax.legend(fontsize=9, frameon=False, loc='center left', bbox_to_anchor=(1.01, 0.5)); ax.spines[['top', 'right']].set_visible(False)
save(fig, 'fig6_threshold')

# Figure 7: probe accuracy
k = pd.read_csv(R + 'knowledge_kettle.csv')
order = ['seq2point', 'transformer', 'hi_s2p', 'hi_s2p_noGRL', 'beacon', 'beacon_noSwap']
grp = [('P2_house', 'test_houses', 'P2, test houses', ''), ('P2_house', 'train_houses', 'P2, training houses', '///'),
       ('P0_random', 'test_houses', 'P0, test houses', '...')]
fig, ax = plt.subplots(figsize=(6.9, 3.1)); w = 0.26
ax.yaxis.grid(True, **GRID)
for gi, (p, ps, lab, hatch) in enumerate(grp):
    for mi, m in enumerate(order):
        s = k[(k.model == m) & (k.protocol == p) & (k.probe_set == ps)].acc
        if len(s) == 0: continue
        ax.bar(mi + (gi - 1) * w, s.mean(), w * 0.95, yerr=s.std(), color=C.get(m, '0.5'), edgecolor='k', lw=0.5,
               hatch=hatch, error_kw=dict(lw=0.7), )
ax.axhline(0.25, ls='--', color='k', lw=0.8); ax.text(len(order) - 0.5, 0.25, ' chance', fontsize=9, ha='left', va='center', clip_on=False)
ax.set_xticks(range(len(order))); ax.set_xticklabels([NICE[m] for m in order], fontsize=9.5)
ax.set_ylabel('House-probe accuracy'); ax.set_ylim(0, 0.65)
from matplotlib.patches import Patch
ax.legend([Patch(facecolor='white', edgecolor='k', hatch=g[3], lw=0.5) for g in grp], [g[2] for g in grp], fontsize=9, frameon=False, ncol=3, loc='lower center', bbox_to_anchor=(0.5, 1.0), borderaxespad=0.2)
ax.spines[['top', 'right']].set_visible(False)
save(fig, 'fig7_probe')

# Figure 8: saliency, one panel per model, P0 vs P2
fig, axes = plt.subplots(1, 2, figsize=(6.9, 2.9), sharey=True)
for ax, m, lab in zip(axes, ['seq2point', 'beacon'], ['(a) Seq2point', '(b) BEACON']):
    ax.axvspan(-4, 0, color='0.92', lw=0, zorder=0); ax.axvspan(0, 4, color='0.97', lw=0, zorder=0)
    ax.axvline(0, color='k', lw=0.6, ls=':')
    for p, ls, mk, nm in [('P2_house', '-', MK[m], 'P2 (house-disjoint)'), ('P0_random', '--', '', 'P0 (random split)')]:
        s = pd.read_csv(R + f'saliency_kettle_{m}_{p}.csv')
        ax.plot(s.minutes, s.saliency / s.saliency.max(), ls, color=C[m] if p == 'P2_house' else '0.35', lw=1.4,
                marker=mk or None, ms=3.5, mec='k', mew=0.3, label=nm)
    ax.set_title(lab, loc='left', fontsize=10); ax.set_xlim(-40, 40); ax.set_xticks(range(-40, 41, 10))
    ax.set_xlabel('Minutes from window centre'); ax.yaxis.grid(True, **GRID); ax.spines[['top', 'right']].set_visible(False)
    ax.legend(fontsize=9, frameon=False, loc='upper right')
axes[0].set_ylabel('Relative saliency')
save(fig, 'fig8_saliency')
print(np.round(OE, 1)); print(np.round(DF, 1))
