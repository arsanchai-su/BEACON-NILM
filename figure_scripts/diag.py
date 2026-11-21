"""Helpers for schematic figures drawn at their printed size: 1 unit = 1 pt, page width 6.9 in = 497 pt."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrowPatch

plt.rcParams['font.family'] = 'Liberation Serif'
plt.rcParams['mathtext.fontset'] = 'stix'
W = 497
FS = 8.5          # body text (pt, as printed)
FT = 9.5          # frame titles
LW = 0.9
STY = {'data': dict(ls=(0, (4, 2.2)), lw=0.85), 'layer': dict(ls='-', lw=0.95), 'op': dict(ls=(0, (1, 1.6)), lw=0.95)}

class Canvas:
    def __init__(self, H):
        self.H = H
        self.fig = plt.figure(figsize=(W / 72, H / 72))
        self.ax = self.fig.add_axes([0, 0, 1, 1]); self.ax.set_xlim(0, W); self.ax.set_ylim(0, H); self.ax.axis('off')
    def T(self, y): return self.H - y
    def frame(self, x, y, w, h, title, left=True):
        self.ax.add_patch(Rectangle((x, self.T(y + h)), w, h, fill=False, ec='black', lw=1.1))
        self.ax.text(x + (6 if left else w / 2), self.T(y + 9), title, ha='left' if left else 'center', va='center',
                     fontsize=FT, fontweight='bold')
    def box(self, x, y, w, h, text, kind='layer', fs=FS, style=None):
        self.ax.add_patch(Rectangle((x, self.T(y + h)), w, h, fill=True, fc='white', ec='black', **STY[kind]))
        self.ax.text(x + w / 2, self.T(y + h / 2), text, ha='center', va='center', fontsize=fs, linespacing=1.12,
                     style=style or 'normal')
        return (x, y, w, h)
    def text(self, x, y, s, ha='center', fs=FS, style='italic'):
        self.ax.text(x, self.T(y), s, ha=ha, va='center', fontsize=fs, style=style, linespacing=1.12)
    def line(self, pts, lw=LW):
        self.ax.plot([p[0] for p in pts], [self.T(p[1]) for p in pts], color='black', lw=lw, solid_joinstyle='miter',
                     solid_capstyle='butt')
    def arrow(self, pts, lw=LW):
        if len(pts) > 2: self.line(pts[:-1], lw)
        (x1, y1), (x2, y2) = pts[-2], pts[-1]
        self.ax.add_patch(FancyArrowPatch((x1, self.T(y1)), (x2, self.T(y2)), arrowstyle='-|>', mutation_scale=7,
                                          color='black', lw=lw, shrinkA=0, shrinkB=0))
    def legend(self, y, items, x0=60, gap=26, note=None):
        x = x0
        for kind, lab in items:
            self.ax.add_patch(Rectangle((x, self.T(y + 5)), 20, 10, fill=False, ec='black', **STY[kind]))
            t = self.ax.text(x + 25, self.T(y), lab, va='center', fontsize=FS)
            self.fig.canvas.draw(); x = t.get_window_extent().x1 / self.fig.dpi * 72 + gap
        if note: self.ax.text(W / 2, self.T(y + 15), note, ha='center', va='center', fontsize=FS)
    def save(self, name):
        import overflow; overflow.check(self.fig, self.ax, placed_in=W / 72, pad_px=1.5 * self.fig.dpi / 72)
        self.fig.savefig(name + '.png', dpi=600, facecolor='white'); self.fig.savefig(name + '.pdf', facecolor='white')
cx = lambda b: b[0] + b[2] / 2
cy = lambda b: b[1] + b[3] / 2
top = lambda b: b[1]
bot = lambda b: b[1] + b[3]
lft = lambda b: b[0]
rgt = lambda b: b[0] + b[2]
