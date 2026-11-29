#!/usr/bin/env python3
"""Add drawn animation frames for companions.

    python3 tools/add_frames.py FILE [FILE ...] [--scale KEY=1.1 ...] [--preview out.png] [--dry]

Each FILE is named after the frame it becomes:
    <id>_wind.png   the wind-up: pulling back before the hit
    <id>_atk.png    the strike: the moment of the hit
    <id>.png        replaces the standing picture itself

The picture can have a transparent background, or a flat one (magenta #FF00FF is the safest, white works
when the character has a dark outline). The flat background is keyed out from the edges inward, so the
same color inside the character is kept.

A new frame is scaled to the standing picture: by default the character in it is made as tall as the
standing one. A pose that reaches up (a raised club) is taller than that, so give it a factor,
for example --scale halmi_atk=1.15. The feet line up by the middle of the bottom few rows of the drawing.

--preview writes a strip of standing | wind-up | strike for each companion touched, feet on one line,
so the scale and stance can be checked before building.
"""
import argparse, base64, io, pathlib, re, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPRITES = ROOT / 'src' / 'parts' / 'b4_sprites.js'
ENTRY = re.compile(r"^  ([a-z_]+): \{ h: ([0-9.]+)(?:, ax: ([0-9.]+))?, src: 'data:image/webp;base64,([A-Za-z0-9+/=]+)' \},$", re.M)


def load_entries(text):
    return {m.group(1): {'h': float(m.group(2)), 'ax': float(m.group(3)) if m.group(3) else None, 'b64': m.group(4), 'span': m.span()} for m in ENTRY.finditer(text)}


def decode(b64):
    return Image.open(io.BytesIO(base64.b64decode(b64))).convert('RGBA')


def key_out(im, tol=42):
    """flat background -> transparent, flooding in from the border only"""
    a = np.asarray(im.convert('RGBA')).astype(np.int16)
    alpha = a[..., 3]
    corners = np.concatenate([a[:4, :4, 3].ravel(), a[:4, -4:, 3].ravel(), a[-4:, :4, 3].ravel(), a[-4:, -4:, 3].ravel()])
    if corners.mean() < 200:  # already transparent around the edge
        return im.convert('RGBA')
    rgb = a[..., :3]
    edge = np.concatenate([rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]])
    bg = np.median(edge, axis=0)
    dist = np.sqrt(((rgb - bg) ** 2).sum(-1))
    near = dist < tol
    lab, _ = ndimage.label(near)
    border = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bgmask = np.isin(lab, list(border))
    # the edge: a pixel next to the background is part drawing, part background. take the nearest solid
    # drawing color F and work out how much of it is in the pixel, so the outline keeps no tint of the background
    ring = ndimage.binary_dilation(bgmask, iterations=3) & ~bgmask
    core = ~bgmask & ~ring
    out = a.copy()
    out[..., 3] = np.where(bgmask, 0, alpha)
    if core.any():
        idx = ndimage.distance_transform_edt(~core, return_indices=True)[1]
        F = rgb[idx[0], idx[1]].astype(np.float32)
        d = F - bg
        dd = np.maximum((d * d).sum(-1), 1.0)
        k = np.clip(((rgb - bg) * d).sum(-1) / dd, 0, 1)
        out[..., 3] = np.where(ring, (alpha * k).astype(np.int16), out[..., 3])
        out[..., :3] = np.where(ring[..., None], F.astype(np.int16), rgb)
    return Image.fromarray(out.astype(np.uint8), 'RGBA')


def trim(im):
    bb = im.getchannel('A').point(lambda v: 255 if v > 24 else 0).getbbox()
    return im.crop(bb) if bb else im


def feet_ax(im):
    a = np.asarray(im.getchannel('A')).astype(np.float32) / 255
    h = a.shape[0]
    rows = a[int(h * 0.93):]
    w = rows.sum(0)
    if w.sum() < 1:
        return 0.5
    return float((w * np.arange(a.shape[1])).sum() / w.sum() / a.shape[1])


def to_b64(im):
    buf = io.BytesIO()
    im.save(buf, 'WEBP', quality=82, method=6)
    return base64.b64encode(buf.getvalue()).decode()


def preview(rows, out):
    H = 220
    tiles = []
    for idle, frames in rows:
        s = H * 0.9 / idle.height
        row = [idle] + frames
        imgs = [f.resize((max(1, round(f.width * s)), max(1, round(f.height * s))), Image.LANCZOS) for f in row]
        w = sum(max(i.width, 120) + 20 for i in imgs)
        t = Image.new('RGBA', (w, H + 20), (200, 168, 117, 255))
        x = 10
        for i in imgs:
            t.alpha_composite(i, (x, H + 5 - i.height))
            x += max(i.width, 120) + 20
        tiles.append(t)
    W = max(t.width for t in tiles)
    sheet = Image.new('RGBA', (W, sum(t.height for t in tiles)), (60, 50, 40, 255))
    y = 0
    for t in tiles:
        sheet.alpha_composite(t, (0, y)); y += t.height
    sheet.convert('RGB').save(out)
    print('preview', out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('files', nargs='+')
    ap.add_argument('--scale', action='append', default=[])
    ap.add_argument('--preview')
    ap.add_argument('--dry', action='store_true')
    ap.add_argument('--tol', type=int, default=42)
    o = ap.parse_args()
    scale = {k: float(v) for k, v in (s.split('=') for s in o.scale)}
    text = SPRITES.read_text(encoding='utf-8')
    E = load_entries(text)
    touched = {}
    for f in o.files:
        p = pathlib.Path(f)
        key = p.stem.lower()
        base = re.sub(r'_(wind|atk)$', '', key)
        if base not in E:
            sys.exit(f'{p.name}: no companion called {base}')
        idle = decode(E[base]['b64'])
        im = trim(key_out(Image.open(p), o.tol))
        if key != base:
            k = scale.get(key, 1.0)
            th = round(idle.height * k)
            im = im.resize((max(1, round(im.width * th / im.height)), th), Image.LANCZOS)
        else:
            # a new standing picture keeps the old pixel height, so sizes on the yard stay the same
            im = im.resize((max(1, round(im.width * idle.height / im.height)), idle.height), Image.LANCZOS)
        ax = round(feet_ax(im), 3)
        line = f"  {key}: {{ h: {E[base]['h']}, ax: {ax}, src: 'data:image/webp;base64,{to_b64(im)}' }},"
        touched.setdefault(base, {})[key] = im
        if o.dry:
            print(f'{key}: {im.width}x{im.height} ax {ax} (dry run)')
            continue
        E = load_entries(text)
        if key in E:
            a, b = E[key]['span']; text = text[:a] + line + text[b:]
        else:
            a, b = E[base]['span']; text = text[:b] + '\n' + line + text[b:]
        print(f'{key}: {im.width}x{im.height} ax {ax}')
    if not o.dry:
        SPRITES.write_text(text, encoding='utf-8')
    if o.preview:
        E = load_entries(SPRITES.read_text(encoding='utf-8'))
        rows = []
        for base, fr in touched.items():
            idle = fr.get(base) or decode(E[base]['b64'])
            rows.append((idle, [fr.get(base + s) or (decode(E[base + s]['b64']) if base + s in E else Image.new('RGBA', (1, 1))) for s in ('_wind', '_atk')]))
        preview(rows, o.preview)


if __name__ == '__main__':
    main()
