"""Figure 2: evaluation workflow (drawn at printed size, 6.9 in wide, 8.5 pt text)."""
from diag import *

c = Canvas(470)
# ---------------- Row 1: data preparation ----------------
c.frame(4, 4, 489, 92, 'Data preparation (REFIT houses; unit of analysis: house)')
d1 = c.box(12, 24, 82, 28, 'Aggregate x\n(metered)', 'data')
d2 = c.box(12, 60, 82, 28, 'Appliance\ntrace y', 'data')
d4 = c.box(112, 24, 128, 28, '8 s grid; gap fill ≤ 24 s;\nclipping', 'op')
d3 = c.box(112, 60, 128, 28, 'Sub-meter sum x$_{den}$\n[L3 only]', 'data')
d5 = c.box(258, 24, 170, 28, '599-sample windows (≈ 80 min);\ndrop houses with on-time < 0.001%', 'op')
c.arrow([(rgt(d1), cy(d1)), (lft(d4), cy(d4))])
c.arrow([(rgt(d2), cy(d2)), (102, cy(d2)), (102, 44), (lft(d4), 44)])
c.arrow([(rgt(d4), cy(d4)), (lft(d5), cy(d5))])
c.arrow([(rgt(d2), cy(d2)), (lft(d3), cy(d3))])

# ---------------- Row 2: split protocols ----------------
RY, RH = 110, 162
PW = (489 - 2 * 4) / 3
def protocol(x, title, s1, s2, parts, leak):
    c.frame(x, RY, PW, RH, title)
    a = c.box(x + 7, RY + 20, PW - 14, 28, s1, 'op')
    b = c.box(x + 7, RY + 58, PW - 14, 28, s2, 'op')
    c.arrow([(cx(a), bot(a)), (cx(a), top(b))])
    bw = (PW - 14 - 2 * 5) / 3
    for i, p in enumerate(parts):
        bx = x + 7 + i * (bw + 5)
        c.box(bx, RY + 100, bw, 28, p, 'data')
        c.arrow([(bx + bw / 2, bot(b)), (bx + bw / 2, RY + 100)])
    c.text(x + PW / 2, RY + 145, leak)
    return x
xs = [4, 4 + PW + 4, 4 + 2 * (PW + 4)]
protocol(xs[0], 'P0  Random windows', 'Pool window centres\nfrom all houses', 'Shuffle; split 80 / 10 / 10',
         ['Train\n80%', 'Val.\n10%', 'Test\n10%'], 'Leaks L1 (window overlap)\nand L2 (same houses)')
protocol(xs[1], 'P1  Chronological', 'Per house: window centres\nin time order', '70% / 10% / 20% in time;\none-window gaps',
         ['Train\nearly', 'Val.\nmiddle', 'Test\nlate'], 'Leaks L2 (same houses)')
protocol(xs[2], 'P2  Grouped house folds', '4 folds: 4 test houses,\n2 validation houses',
         'Train on 10 other houses;\ntrain-only normalisation', ['Train\nhouses', 'Val.\nhouses', 'Test\nhouses'],
         'Reference: no house overlap')
# data -> protocols
c.line([(cx(d5), bot(d5)), (cx(d5), 103)]); c.line([(xs[0] + PW / 2, 103), (xs[2] + PW / 2, 103)])
for x in xs: c.arrow([(x + PW / 2, 103), (x + PW / 2, RY)])

# ---------------- Row 3: fitting, leakage, evaluation ----------------
FY, FH = 286, 150
c.frame(4, FY, 140, FH, 'Model fitting')
m1 = c.box(11, FY + 20, 126, 42, 'Fit on training windows:\nseq2point, Transformer,\nHI-S2P, BEACON')
m2 = c.box(11, FY + 72, 126, 42, 'Select epoch and on/off\nthreshold on validation\nhouses only', 'op')
m3 = c.box(11, FY + 124, 126, 18, 'Clean model per split', 'data')
c.arrow([(cx(m1), bot(m1)), (cx(m1), top(m2))]); c.arrow([(cx(m2), bot(m2)), (cx(m2), top(m3))])
# protocols -> fitting
c.line([(xs[0] + PW / 2, RY + RH), (xs[0] + PW / 2, 279)]); c.line([(xs[1] + PW / 2, RY + RH), (xs[1] + PW / 2, 279)])
c.line([(xs[2] + PW / 2, RY + RH), (xs[2] + PW / 2, 279)]); c.line([(xs[2] + PW / 2, 279), (74, 279)])
c.arrow([(74, 279), (74, FY)])

LX, LWd = 148, 198
c.frame(LX, FY, LWd, FH, 'Leakage variants (one at a time)')
ly = FY + 20
for t in ['L3  Train and test on sub-meter sum x$_{den}$\n(retrained under P2, seed 0)',
          'L4  Rescale outputs to the test-house\ntarget mean and standard deviation',
          'L5  Score only windows that\ncontain activations',
          'L6  Select the checkpoint by test-set MAE']:
    c.box(LX + 7, ly, LWd - 14, 28, t, 'op'); ly += 31.5
c.arrow([(rgt(m3), cy(m3)), (LX, cy(m3))])

EX = 350; EW = 493 - EX
c.frame(EX, FY, EW, FH, 'Evaluation per test house')
e1 = c.box(EX + 7, FY + 20, EW - 14, 28, 'MAE, SAE, NDE, F1,\nprecision, recall', 'op')
e2 = c.box(EX + 7, FY + 55, EW - 14, 40, 'Optimism vs P2 clean\n(same model): Opt$_{ER}$,\nΔF1, ΔPrecision', 'op')
e3 = c.box(EX + 7, FY + 102, EW - 14, 28, 'Error ratio =\nMAE / MAE$_{\\mathrm{always\\text{-}off}}$', 'op')
c.arrow([(cx(e1), bot(e1)), (cx(e1), top(e2))]); c.arrow([(cx(e2), bot(e2)), (cx(e2), top(e3))])
c.arrow([(LX + LWd, FY + 75), (EX, FY + 75)])
c.text(EX + EW / 2, FY + 140, 'Optimism tables (Tables 5, 6)')

c.legend(448, [('data', 'Data'), ('layer', 'Trainable step'), ('op', 'Operation without parameters')], x0=70,
         note=None)
c.text(W / 2, 462, 'L1–L6 = leakage channels; P2 clean = reference; Val. = validation', style='normal')
c.save('fig2_workflow')
