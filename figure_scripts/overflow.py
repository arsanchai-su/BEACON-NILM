from matplotlib.patches import Rectangle
def check(fig, ax, placed_in=6.9, pad_px=4):
    fig.canvas.draw(); r = fig.canvas.get_renderer()
    scale = placed_in / fig.get_figwidth()
    rects = [p for p in ax.patches if isinstance(p, Rectangle)]
    bad = []; minpt = 99
    for t in ax.texts:
        if not t.get_text().strip(): continue
        minpt = min(minpt, t.get_fontsize() * scale)
        bb = t.get_window_extent(r)
        fb = fig.bbox
        if bb.x0 < fb.x0 or bb.x1 > fb.x1 or bb.y0 < fb.y0 or bb.y1 > fb.y1: bad.append(('outside figure', t.get_text()[:40]))
        cx, cy = (bb.x0 + bb.x1) / 2, (bb.y0 + bb.y1) / 2
        cont = [p.get_window_extent(r) for p in rects if p.get_window_extent(r).contains(cx, cy)]
        if not cont: continue
        rb = min(cont, key=lambda b: b.width * b.height)
        if bb.x0 < rb.x0 + pad_px or bb.x1 > rb.x1 - pad_px or bb.y0 < rb.y0 + pad_px or bb.y1 > rb.y1 - pad_px:
            bad.append((f'overflow ({bb.width:.0f}x{bb.height:.0f} in {rb.width:.0f}x{rb.height:.0f})', t.get_text()[:45].replace(chr(10), ' | ')))
    print(f'min printed font {minpt:.1f} pt; {len(bad)} problems')
    for b in bad: print('  ', b)
