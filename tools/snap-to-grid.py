#!/usr/bin/env python3
"""
Turn an upscaled "pixel art" image into true pixel art: one image pixel per art pixel.

Image generators and screenshots give you pixel art blown up by some factor, with
soft edges and a flat background. This takes one clean colour per art pixel,
removes the background, and writes a PNG at native size plus an enlarged preview
to check by eye.

    python3 tools/snap-to-grid.py sheet.png out.png --size 128x256     # best: the native size is known
    python3 tools/snap-to-grid.py in.png out.png --cell 16             # or the scale factor is known
    python3 tools/snap-to-grid.py in.png out.png                       # or let it find the grid
    python3 tools/snap-to-grid.py in.png out.png --crop 0,708,1206,1914
    python3 tools/snap-to-grid.py in.png out.png --bg ff00ff           # background colour, if not the corner pixel
    python3 tools/snap-to-grid.py in.png out.png --keep-bg             # opaque art, e.g. a floor tile
    python3 tools/snap-to-grid.py in.png out.png --no-trim             # keep the full canvas (sprite sheets)

Finding the grid on its own is exact for clean whole-number upscales. Generator
output often has an uneven grid (pixels of slightly different sizes); there it
can pick the wrong size, so pass --size or --cell and check the preview.
public/art/me.png was made from a phone screenshot with:
    --crop 0,708,1206,1914 --cell 18.08

Needs Pillow and numpy.
"""
import argparse
from collections import deque

import numpy as np
from PIL import Image


def peaks(strength: np.ndarray) -> np.ndarray:
    """Keeps only the local maxima of an edge-strength profile, so blurry edges count once, at their centre."""
    v = strength.astype(float)
    out = np.zeros_like(v)
    floor = v.max() * 0.04
    for i in range(len(v)):
        lo, hi = max(0, i - 3), min(len(v), i + 4)
        if v[i] > floor and v[i] == v[lo:hi].max():
            out[i] = v[i]
    return out


def find_cell(edges: np.ndarray, lo: float, hi: float):
    """Best (cell size, offset) for a 1D histogram of colour edges."""
    total = edges.sum()
    if total == 0:
        return 1.0, 0.0
    pos = np.arange(len(edges))
    tol = 2.0  # source pixels; fixed, so a cell twice the true size cannot win by being sloppier

    def score(cell: float, off: float) -> float:
        d = np.abs(((pos - off + cell / 2) % cell) - cell / 2)
        hit = (edges * np.clip(1 - d / tol, 0, None)).sum() / total
        return hit - min(1.0, tol / cell)  # minus what random edges would score

    def search(cells, off_step: float):
        best = (-9.0, 1.0, 0.0)
        for cell in cells:
            for off in np.arange(0, cell, off_step):
                sc = score(cell, off)
                if sc > best[0]:
                    best = (sc, float(cell), float(off))
        return best

    if hi <= lo:
        _, cell, off = search([lo], 0.25)
        return cell, off
    _, cell, _ = search(np.arange(lo, hi + 0.001, 0.1), 1.0)
    _, cell, off = search(np.arange(max(lo, cell - 0.15), min(hi, cell + 0.15) + 0.001, 0.01), 0.25)
    return cell, off


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('src')
    ap.add_argument('out')
    ap.add_argument('--crop', help='x0,y0,x1,y1 in source pixels, applied first')
    ap.add_argument('--cell', type=float, help='source pixels per art pixel, if known')
    ap.add_argument('--size', help='native size WxH in art pixels, if known (sets the cell exactly)')
    ap.add_argument('--min-cell', type=float, default=3)
    ap.add_argument('--max-cell', type=float, default=48)
    ap.add_argument('--bg', default='auto', help="background colour to remove: auto (corner pixel), or a hex like ff00ff")
    ap.add_argument('--tolerance', type=int, default=30, help='how close to the background colour counts as background')
    ap.add_argument('--keep-bg', action='store_true', help='do not remove any background')
    ap.add_argument('--no-trim', action='store_true', help='keep the full canvas instead of cropping to the art')
    ap.add_argument('--keep-specks', action='store_true', help='keep stray blobs that are not attached to the main shape')
    ap.add_argument('--preview', type=int, default=8, help='scale of the preview image (0 for none)')
    a = ap.parse_args()

    im = Image.open(a.src).convert('RGBA')
    if a.crop:
        im = im.crop(tuple(int(v) for v in a.crop.split(',')))
    src = np.array(im).astype(int)
    H, W = src.shape[:2]
    rgb = src[:, :, :3]

    if a.size:
        nx, ny = (int(v) for v in a.size.lower().split('x'))
        cx, cy, ox, oy = W / nx, H / ny, 0.0, 0.0
    else:
        ex = peaks(np.abs(np.diff(rgb, axis=1)).sum(axis=2).sum(axis=0))
        ey = peaks(np.abs(np.diff(rgb, axis=0)).sum(axis=2).sum(axis=1))
        if a.cell:
            cx = cy = a.cell
            _, ox = find_cell(ex, a.cell, a.cell)
            _, oy = find_cell(ey, a.cell, a.cell)
        else:
            cx, ox = find_cell(ex, a.min_cell, a.max_cell)
            cy = cx
            _, oy = find_cell(ey, cx, cx)
        ox, oy = (ox + 1) % cx, (oy + 1) % cy  # an edge sits between pixel n and n+1
        nx, ny = int((W - ox) // cx) + 1, int((H - oy) // cy) + 1
        ox, oy = ox - cx, oy - cy  # include the partial first cell
        nx, ny = nx + 1, ny + 1
    print(f'grid: {cx:.2f} x {cy:.2f} source px per art px, {nx} x {ny} cells')

    # One colour per cell: the median of its middle, which ignores soft edges.
    grid = np.zeros((ny, nx, 4), dtype=np.uint8)
    for j in range(ny):
        for i in range(nx):
            xa, xb = int(round(ox + (i + 0.3) * cx)), int(round(ox + (i + 0.7) * cx))
            ya, yb = int(round(oy + (j + 0.3) * cy)), int(round(oy + (j + 0.7) * cy))
            xa, ya, xb, yb = max(0, xa), max(0, ya), min(W, max(xb, xa + 1)), min(H, max(yb, ya + 1))
            if xa >= W or ya >= H or xb <= xa or yb <= ya:
                continue
            block = src[ya:yb, xa:xb].reshape(-1, 4)
            med = np.median(block, axis=0)
            grid[j, i] = (int(med[0]), int(med[1]), int(med[2]), 255 if med[3] > 127 else 0)

    if not a.keep_bg:
        if a.bg == 'auto':
            bg = rgb[0, 0]
        else:
            bg = np.array([int(a.bg[k : k + 2], 16) for k in (0, 2, 4)])
        near = (np.abs(grid[:, :, :3].astype(int) - bg).max(axis=2) <= a.tolerance) | (grid[:, :, 3] == 0)
        # Flood in from the border, so background-coloured details inside the art (teeth, shoes) survive.
        seen = np.zeros((ny, nx), bool)
        dq = deque()
        for y in range(ny):
            for x in range(nx):
                if (y in (0, ny - 1) or x in (0, nx - 1)) and near[y, x]:
                    seen[y, x] = True
                    dq.append((y, x))
        while dq:
            y, x = dq.popleft()
            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                yy, xx = y + dy, x + dx
                if 0 <= yy < ny and 0 <= xx < nx and near[yy, xx] and not seen[yy, xx]:
                    seen[yy, xx] = True
                    dq.append((yy, xx))
        grid[seen] = 0

        if not a.keep_specks:
            solid = grid[:, :, 3] > 0
            label = np.zeros((ny, nx), int)
            sizes = {}
            n = 0
            for y in range(ny):
                for x in range(nx):
                    if solid[y, x] and not label[y, x]:
                        n += 1
                        label[y, x] = n
                        dq = deque([(y, x)])
                        count = 0
                        while dq:
                            p, q = dq.popleft()
                            count += 1
                            for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                                yy, xx = p + dy, q + dx
                                if 0 <= yy < ny and 0 <= xx < nx and solid[yy, xx] and not label[yy, xx]:
                                    label[yy, xx] = n
                                    dq.append((yy, xx))
                        sizes[n] = count
            if sizes:
                biggest = max(sizes.values())
                for k, v in sizes.items():
                    if v < max(4, biggest * 0.02):
                        grid[label == k] = 0

    if not a.no_trim and (grid[:, :, 3] > 0).any():
        ys, xs = np.where(grid[:, :, 3] > 0)
        grid = grid[ys.min() : ys.max() + 1, xs.min() : xs.max() + 1]

    out = Image.fromarray(grid)
    out.save(a.out)
    colours = len({tuple(p) for p in grid.reshape(-1, 4) if p[3]})
    print(f'wrote {a.out}: {out.width} x {out.height} art px, {colours} colours')
    if a.preview:
        big = out.resize((out.width * a.preview, out.height * a.preview), Image.NEAREST)
        back = Image.new('RGBA', big.size, (139, 141, 152, 255))
        back.alpha_composite(big)
        name = a.out.rsplit('.', 1)[0] + '-preview.png'
        back.convert('RGB').save(name)
        print(f'wrote {name}')


if __name__ == '__main__':
    main()
