import pandas as pd, numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9})
OUT = './'
C = {'ES': '#1b6ca8', 'US': '#d4720b', 'IN': '#2e8b57'}
NAME = {'ES': 'Spain', 'US': 'USA', 'IN': 'India'}

# ---------- Fig 4 ----------
d = pd.read_csv('../results/power_results.csv')
fig, ax = plt.subplots(1, 2, figsize=(7.1, 3.0))
off = {'ES': -0.04, 'US': 0.0, 'IN': 0.04}
for c in ['ES', 'US', 'IN']:
    g = d[d.country == c].groupby('A')
    ax[0].plot(g.A.first() + off[c], g.claim.mean(), 'o-', color=C[c], ms=4, lw=1.2, label=f'{NAME[c]}: any claim')
    ax[0].plot(g.A.first() + off[c], g.correct.mean(), 's--', color=C[c], ms=4, lw=1.0, mfc='white', label=f'{NAME[c]}: correct')
ax[0].axhline(0.8, color='0.4', lw=0.8, ls=':')
ax[0].text(2.05, 0.81, '80%', fontsize=7, color='0.4', ha='right', va='bottom')
ax[0].set(xlabel='Planted effect size A (1 = synthetic truth)', ylabel='Share of replicates', ylim=(-0.03, 1.03), xticks=[0, 0.25, 0.5, 1, 2])
ax[0].legend(fontsize=6.5, frameon=False, ncol=1, loc='upper left')
ax[0].set_title('a', loc='left', fontweight='bold')
rng = np.random.default_rng(0)
for c in ['ES', 'US', 'IN']:
    s = d[d.country == c]
    x = s.A + off[c] + rng.uniform(-0.015, 0.015, len(s))
    mk = np.where(s.claim, 'o', 'x')
    for m in ['o', 'x']:
        k = mk == m
        ax[1].scatter(x[k], s.onset_W[k], marker=m, s=14 if m == 'o' else 10, color=C[c], lw=0.8,
                      label=NAME[c] if m == 'x' else None)
ax[1].axhspan(31.9 - 1.5, 31.9 + 1.5, color='0.85', zorder=0)
ax[1].axhline(31.9, color='k', lw=0.8, ls='--')
ax[1].text(2.1, 31.9, 'planted\n31.9 °C ± 1.5', fontsize=6.5, va='center', ha='right')
ax[1].set(xlabel='Planted effect size A', ylabel='Recovered onset, diffWOFOST (°C)', xticks=[0, 0.25, 0.5, 1, 2])
ax[1].legend(fontsize=6.5, frameon=False, loc='upper right', bbox_to_anchor=(1.0, 0.8), ncol=3, title='× no claim   ● claim', title_fontsize=6.5)
ax[1].set_title('b', loc='left', fontweight='bold')
for a in ax:
    a.spines[['top', 'right']].set_visible(False)
fig.tight_layout()
fig.savefig(OUT + 'Fig4.tif', dpi=600, pil_kwargs={'compression': 'tiff_lzw'})
fig.savefig(OUT + 'Fig4.png', dpi=200)

# ---------- diagram helper ----------
def box(ax, x, y, w, h, txt, fc='#eef3f8', ec='#1b6ca8', fs=8, bold=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle='round,pad=0.02,rounding_size=0.06', fc=fc, ec=ec, lw=1))
    ax.text(x, y, txt, ha='center', va='center', fontsize=fs, fontweight='bold' if bold else 'normal')
def arr(ax, x1, y1, x2, y2, txt=None):
    ax.annotate('', xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle='-|>', lw=1, color='0.25'))
    if txt:
        ax.text((x1 + x2) / 2 + 0.05, (y1 + y2) / 2, txt, fontsize=7, color='0.25', va='center')

# ---------- Fig 1 ----------
fig, ax = plt.subplots(figsize=(7.1, 3.6)); ax.set_xlim(0, 10); ax.set_ylim(0, 5); ax.axis('off')
box(ax, 1.3, 4.2, 2.5, 0.9, 'Daily weather,\ncrop calendar, yields,\nfAPAR', fc='#f5f5f5', ec='0.4', fs=7.5)
box(ax, 4.2, 4.6, 2.3, 0.6, 'diffWOFOST + h(T)', bold=True)
box(ax, 4.2, 3.8, 2.3, 0.6, 'LINTUL-5 + h(T)', bold=True)
arr(ax, 2.65, 4.3, 3.05, 4.55); arr(ax, 2.65, 4.1, 3.05, 3.85)
box(ax, 7.75, 4.2, 3.4, 1.3, 'Learned curves h_W(T), h_L(T)\nhybrid log-yield models M0–M3\nsymbolic distillation', fc='#fdf3e7', ec='#d4720b')
arr(ax, 5.35, 4.55, 6.05, 4.35); arr(ax, 5.35, 3.85, 6.05, 4.05)
checks = ['1  Heat exposure\n≥ 200 window days > 31 °C\nin each model',
          '2  Cross-model agreement\nonsets within 1 °C,\ncurve difference ≤ 0.05',
          '3  Out-of-sample gain\nM3 test RMSE < M1\nin both models']
xs = [1.7, 5.0, 8.3]
for x, t in zip(xs, checks):
    box(ax, x, 2.2, 2.9, 1.1, t, fc='#ffffff', ec='0.3', fs=7.5)
arr(ax, 7.6, 3.5, 7.6, 3.05); ax.plot([1.7, 8.3], [3.0, 3.0], color='0.25', lw=1)
for x in xs:
    arr(ax, x, 3.0, x, 2.78)
box(ax, 3.0, 0.6, 4.5, 0.65, 'All pass → claim heat-stress response', fc='#e6f4ea', ec='#2e8b57', fs=8, bold=True)
box(ax, 7.2, 0.6, 3.0, 0.65, 'Any fails → no claim', fc='#fbe9e7', ec='#b23a2b', fs=8, bold=True)
ax.plot([1.7, 8.3], [1.42, 1.42], color='0.25', lw=1)
for x in xs:
    ax.plot([x, x], [1.65, 1.42], color='0.25', lw=1)
arr(ax, 3.0, 1.42, 3.0, 0.95); arr(ax, 7.2, 1.42, 7.2, 0.95)
fig.savefig(OUT + 'Fig1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'})
fig.savefig(OUT + 'Fig1.png', dpi=200, bbox_inches='tight')

# ---------- Fig S1 ----------
fig, ax = plt.subplots(figsize=(7.0, 3.0)); ax.set_xlim(0, 11.5); ax.set_ylim(0, 4.4); ax.axis('off')
box(ax, 1.2, 2.2, 2.2, 0.9, 'Temperature in\nanthesis window', fc='#f5f5f5', ec='0.4')
box(ax, 4.8, 3.5, 3.4, 0.8, 'Heat stress H* (target)\nramp 31 → 40 °C', bold=False)
box(ax, 4.8, 0.9, 3.4, 0.8, 'Canopy damage U (hidden)\nramp 27 → 37 °C, ≤ 60% LAI', fc='#fdf3e7', ec='#d4720b')
box(ax, 10.0, 3.5, 2.2, 0.8, 'Yield\n(observed)', fc='#ffffff', ec='0.3', bold=True)
box(ax, 10.0, 0.9, 2.2, 0.8, 'LAI at DVS 1.3\n(observed)', fc='#ffffff', ec='0.3', bold=True)
arr(ax, 2.35, 2.5, 3.25, 3.3); arr(ax, 2.35, 1.9, 3.25, 1.1)
arr(ax, 6.55, 3.5, 8.85, 3.5); ax.text(7.6, 3.62, '(1 − H*)', fontsize=7, ha='center', color='0.25')
arr(ax, 6.55, 1.2, 8.9, 3.1); ax.text(7.75, 2.0, '(1 − 0.5 U)', fontsize=7, color='0.25', ha='left')
arr(ax, 6.55, 0.9, 8.85, 0.9); ax.text(7.6, 0.72, '(1 − U)', fontsize=7, ha='center', va='top', color='0.25')
fig.savefig(OUT + 'FigS1.tif', dpi=600, bbox_inches='tight', pil_kwargs={'compression': 'tiff_lzw'})
fig.savefig(OUT + 'FigS1.png', dpi=200, bbox_inches='tight')

# Figs. 2 and 3 are the result figures written by Notebooks 2 and 3 (nb2_results.png, nb3_results.png).
print('ok')
