"""Figure 3: BEACON architecture (drawn at printed size, 6.9 in wide, 8.5 pt text)."""
from diag import *

c = Canvas(500)
# ---------------- Row 1: input ----------------
c.frame(12, 4, 481, 92, 'Input')
xin = c.box(20, 24, 112, 28, 'Aggregate window x\n(W × 1)', 'data')
yin = c.box(20, 60, 112, 28, 'Appliance trace y (W × 1)\n[training only]', 'data')
swp = c.box(148, 42, 164, 34, 'Background swap [training only]\nx′ = b$_\\pi$ + y,  b = max(x − y, 0)', 'op')
enc = c.box(328, 42, 156, 34, 'Shift-invariant encoding\n[x − min x, Δx, |Δx|]  (3 × W)', 'op')
c.arrow([(rgt(xin), cy(xin)), (140, cy(xin)), (140, 52), (lft(swp), 52)])
c.arrow([(rgt(yin), cy(yin)), (140, cy(yin)), (140, 66), (lft(swp), 66)])
c.arrow([(rgt(swp), cy(swp)), (lft(enc), cy(enc))])

# ---------------- Row 2: branches and head ----------------
RY, RH = 112, 268
GAP = 16
CW = (481 - 2 * GAP) / 3
GX, LX, HX = 12, 12 + CW + GAP, 12 + 2 * (CW + GAP)
IW = CW - 14
c.frame(GX, RY, CW, RH, 'Global branch (whole window)')
g1 = c.box(GX + 7, RY + 20, IW, 20, 'Conv1d (3 → 64, k = 5)')
g2 = c.box(GX + 7, RY + 50, IW, 20, 'GELU, average pooling (÷4)', 'op')
g3 = c.box(GX + 7, RY + 80, IW, 30, 'Dilated residual blocks × 5\n(64 → 64, d = 1, 2, 4, 8, 16)')
g4a = c.box(GX + 7, RY + 122, 84, 30, 'Attention pooling\n(Conv1d 64 → 1)')
g4b = c.box(GX + 97, RY + 122, IW - 90, 30, 'Mean\npooling', 'op')
g5 = c.box(GX + 7, RY + 164, IW, 30, 'Concatenation g\n(64 + 64 = 128)', 'op')
g6 = c.box(GX + 7, RY + 206, IW, 30, 'Fully connected g → (γ, β)\n(128 → 128)')
for a, b in [(g1, g2), (g2, g3), (g5, g6)]: c.arrow([(cx(a), bot(a)), (cx(b), top(b))])
for b in (g4a, g4b): c.arrow([(cx(b), bot(g3)), (cx(b), top(b))]); c.arrow([(cx(b), bot(b)), (cx(b), top(g5))])

c.frame(LX, RY, CW, RH, 'Local branch (full resolution)')
l1 = c.box(LX + 7, RY + 20, IW, 30, 'Centre crop ±64 samples\n(3 × 129)', 'op')
l2 = c.box(LX + 7, RY + 60, IW, 20, 'Conv1d (3 → 64, k = 3)')
l3 = c.box(LX + 7, RY + 90, IW, 30, 'Dilated residual blocks × 4\n(64 → 64, d = 1, 2, 4, 8)')
l4 = c.box(LX + 7, RY + 132, IW, 30, 'FiLM conditioning\nh $\\odot$ (1 + tanh γ) + β', 'op')
l5 = c.box(LX + 7, RY + 174, IW, 30, 'Centre sample + max pooling\n(64 + 64)', 'op')
for a, b in [(l1, l2), (l2, l3), (l3, l4), (l4, l5)]: c.arrow([(cx(a), bot(a)), (cx(b), top(b))])
# (gamma, beta) -> FiLM
xg1 = GX + CW + GAP / 2
c.arrow([(rgt(g6), cy(g6)), (xg1, cy(g6)), (xg1, cy(l4)), (lft(l4), cy(l4))])

c.frame(HX, RY, CW, RH, 'Fusion and head')
h1 = c.box(HX + 7, RY + 20, IW, 30, 'Concatenation\n(64 + 64 + 128 = 256)', 'op')
h2 = c.box(HX + 7, RY + 60, IW, 20, 'Fully connected (256 → 256)')
h3 = c.box(HX + 7, RY + 90, IW, 20, 'GELU, dropout (0.2)', 'op')
hw = (IW - 6) / 2
h4a = c.box(HX + 7, RY + 122, hw, 30, 'Linear 256 → 1\nlogit z')
h4b = c.box(HX + 13 + hw, RY + 122, hw, 30, 'Linear 256 → 1\namplitude')
h5a = c.box(HX + 7, RY + 162, hw, 20, 'P(on) = σ(z)', 'op')
h5b = c.box(HX + 13 + hw, RY + 162, hw, 20, 'a = σ(·) · P$_{max}$', 'op')
h6 = c.box(HX + 7, RY + 194, IW, 42, 'Gate and physical bound\nŷ = min(1[σ(z) > τ] · a, x$_c$), ŷ ≥ 0\nτ chosen on validation houses', 'op')
for a, b in [(h1, h2), (h2, h3)]: c.arrow([(cx(a), bot(a)), (cx(b), top(b))])
for a, b in [(h4a, h5a), (h4b, h5b), (h5a, h6), (h5b, h6)]: c.arrow([(cx(a), bot(a)), (cx(a), top(b))])
for b in (h4a, h4b): c.arrow([(cx(b), bot(h3)), (cx(b), top(b))])
out = c.box(HX + 7, RY + 246, IW, 18, 'Output: ŷ (W) at window centre', 'data')
c.arrow([(cx(h6), bot(h6)), (cx(h6), top(out))])
# local + global -> head concat
xa, xb = LX + CW + 5, LX + CW + 11          # two lanes in the gap before the head
c.arrow([(rgt(l5), cy(l5)), (xa, cy(l5)), (xa, cy(h1) - 6), (lft(h1), cy(h1) - 6)])   # local features
c.line([(lft(g5), cy(g5)), (5, cy(g5)), (5, RY + RH + 8), (xb, RY + RH + 8), (xb, cy(h1) + 6)])
c.arrow([(xb, cy(h1) + 6), (lft(h1), cy(h1) + 6)])                                      # global vector g

# encoder -> both branches
c.line([(cx(enc), bot(enc)), (cx(enc), 104), (GX + CW / 2, 104)])
c.arrow([(GX + CW / 2, 104), (GX + CW / 2, RY)]); c.arrow([(LX + CW / 2, 104), (LX + CW / 2, RY)])

# ---------------- Row 3: training objective ----------------
OY = 396
c.frame(12, OY, 481, 62, 'Training objective [training only]')
c.box(20, OY + 20, 465, 36,
      'L = MSE(ŷ, y) on normalised power  +  0.5 · Focal-BCE(z, 1[y > P$_{on}$])  +  ℓ$_1$(a, y | on) / P$_{max}$\n'
      '+  λ$_c$ · [ 1 − cos( f(x), f(x′) )  +  ( σ(z) − σ(z′) )$^2$ ]   (background-swap consistency)', 'op')

c.legend(470, [('data', 'Data'), ('layer', 'Trainable layer'), ('op', 'Operation without parameters')], x0=70)
c.text(W / 2, 486, 'W = 599 samples (80 min at 8 s); P$_{on}$ = 1500 W; P$_{max}$ = 3998 W; λ$_c$ = 0.2; '
       'ŷ = σ(z)·a during training', style='normal')
c.save('fig3_arch')
