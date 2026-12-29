#!/usr/bin/env python3
"""
Trim blank white margins from Faiq-ul-Bayan Mushaf page WebP scans.

Safety model:
  * Mask = pixels darker than their local paper background (handles off-white scans).
  * Full-bleed pages (cover / artwork) are detected by non-paper borders and skipped.
  * Small isolated marks touching the scan border (scanner dust / tabs) are ignored
    when computing the content box; real content (frames, marginal labels) is kept.
  * Small isolated specks far from any real ink are treated as dust.
  * Every page is cropped to its own content box + a uniform safety padding, so
    nothing printed is ever cut and all pages keep a consistent breathing margin.
  * Originals are copied to --backup before any overwrite, and the saved image is
    compared against the intended crop (PSNR) as a sanity check.
"""

import argparse
import io
import json
import os
import re
import shutil
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

import cv2
import numpy as np
from PIL import Image

DEFAULTS = dict(
    pad=20,
    quality=85,
    method=6,
    ink_delta=28,
    edge_touch=2,
    edge_artifact_max_area=600,
    dust_area=20,
    dust_dim=10,
    dust_radius=8,
)


def natural_page_no(name):
    m = re.match(r'p(\d+)', name)
    return int(m.group(1)) if m else 10 ** 9


def compute_plan(gray, cfg):
    h, w = gray.shape
    band = 8
    edges = np.concatenate([
        gray[:band, :].ravel(), gray[-band:, :].ravel(),
        gray[:, :band].ravel(), gray[:, -band:].ravel(),
    ])
    bright_frac = float(np.mean(edges > 195))
    if bright_frac < 0.55:
        return dict(skip='full-bleed/non-paper border', bright_frac=round(bright_frac, 3))

    bg = cv2.GaussianBlur(cv2.medianBlur(gray, 31), (0, 0), 12)
    diff = bg.astype(np.int16) - gray.astype(np.int16)
    mask = (diff > cfg['ink_delta']).astype(np.uint8)
    n, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)

    comps = []
    ignored_edge = []
    for i in range(1, n):
        x, y, bw, bh, area = [int(v) for v in stats[i]]
        if area < 6:
            continue
        touch = (x <= cfg['edge_touch'] or y <= cfg['edge_touch']
                 or x + bw >= w - cfg['edge_touch'] or y + bh >= h - cfg['edge_touch'])
        if touch and area < cfg['edge_artifact_max_area']:
            ignored_edge.append([x, y, bw, bh, area])
            continue
        comps.append((i, x, y, bw, bh, area))

    if not comps:
        return dict(skip='no ink found')

    # Dust filter: tiny specks (small in both area and width/height) that are
    # isolated from every other ink component. Small real print (digits, diacritics,
    # marginal symbols) is never matched because it either is larger or has a
    # neighbouring component within the isolation radius.
    kept = []
    ignored_dust = []
    for idx, c in enumerate(comps):
        i, x, y, bw, bh, area = c
        is_speck = area <= cfg['dust_area'] and max(bw, bh) <= cfg['dust_dim']
        if is_speck and cfg['dust_radius'] > 0:
            x1 = x + bw - 1
            y1 = y + bh - 1
            R = cfg['dust_radius']
            isolated = True
            for jdx, o in enumerate(comps):
                if jdx == idx:
                    continue
                ox, oy, obw, obh = o[1], o[2], o[3], o[4]
                if ox - R <= x1 and ox + obw - 1 + R >= x and oy - R <= y1 and oy + obh - 1 + R >= y:
                    isolated = False
                    break
            if isolated:
                ignored_dust.append([x, y, bw, bh, area])
                continue
        kept.append(c)

    if not kept:
        return dict(skip='only dust found')

    x0 = min(c[1] for c in kept)
    y0 = min(c[2] for c in kept)
    x1 = max(c[1] + c[3] - 1 for c in kept)
    y1 = max(c[2] + c[4] - 1 for c in kept)

    pad = cfg['pad']
    cx0 = max(0, x0 - pad)
    cy0 = max(0, y0 - pad)
    cx1 = min(w, x1 + 1 + pad)
    cy1 = min(h, y1 + 1 + pad)
    crop = (cx0, cy0, cx1, cy1)
    return dict(
        crop=crop,
        orig=(w, h),
        new=(cx1 - cx0, cy1 - cy0),
        content_bbox=(x0, y0, x1, y1),
        trim=dict(left=cx0, top=cy0, right=w - cx1, bottom=h - cy1),
        ignored_edge=ignored_edge,
        ignored_dust=ignored_dust,
    )


def process_one(args):
    src, dst, preview_path, backup_dir, cfg, dry_run = args
    name = os.path.basename(src)
    t0 = time.time()
    raw = np.fromfile(src, dtype=np.uint8)
    bgr = cv2.imdecode(raw, cv2.IMREAD_COLOR)
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    plan = compute_plan(gray, cfg)
    out = dict(name=name, **plan)

    if 'skip' in plan:
        out['action'] = 'unchanged'
        if not dry_run and dst != src:
            shutil.copy2(src, dst)
        out['secs'] = round(time.time() - t0, 2)
        return out

    crop = plan['crop']
    w, h = plan['orig']
    if crop == (0, 0, w, h):
        out['action'] = 'unchanged'
        if not dry_run and dst != src:
            shutil.copy2(src, dst)
        out['secs'] = round(time.time() - t0, 2)
        return out

    out['action'] = 'crop'
    if dry_run and not preview_path:
        out['secs'] = round(time.time() - t0, 2)
        return out

    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
    pil_full = Image.fromarray(rgb)
    pil_crop = pil_full.crop(crop)

    if dry_run:
        if preview_path:
            max_h = 760
            scale = max_h / h
            left = pil_full.resize((int(w * scale), max_h), Image.LANCZOS)
            cw, ch = pil_crop.size
            right = pil_crop.resize((int(cw * scale), int(ch * scale)), Image.LANCZOS)
            canvas = Image.new('RGB', (left.width + right.width + 12, max(left.height, right.height)), (220, 40, 40))
            canvas.paste(left, (0, 0))
            canvas.paste(right, (left.width + 12, 0))
            lw = max(2, int(3 / scale))
            from PIL import ImageDraw
            d = ImageDraw.Draw(canvas)
            d.rectangle([crop[0] * scale, crop[1] * scale, crop[2] * scale, crop[3] * scale], outline=(220, 40, 40), width=lw)
            os.makedirs(os.path.dirname(preview_path), exist_ok=True)
            canvas.save(preview_path, 'JPEG', quality=88)
            out['preview'] = preview_path
        out['secs'] = round(time.time() - t0, 2)
        return out

    # apply mode
    if backup_dir:
        bpath = os.path.join(backup_dir, name)
        if not os.path.exists(bpath):
            os.makedirs(backup_dir, exist_ok=True)
            shutil.copy2(src, bpath)

    buf = io.BytesIO()
    pil_crop.save(buf, 'WEBP', quality=cfg['quality'], method=cfg['method'])
    data = buf.getvalue()
    tmp = dst + '.tmp'
    with open(tmp, 'wb') as fh:
        fh.write(data)
    os.replace(tmp, dst)

    # verify saved file
    dec = np.asarray(Image.open(io.BytesIO(data)).convert('RGB'), dtype=np.float32)
    ref = np.asarray(pil_crop, dtype=np.float32)
    mse = float(np.mean((dec - ref) ** 2))
    psnr = 99.0 if mse == 0 else float(10 * np.log10(255.0 ** 2 / mse))
    out['bytes_before'] = os.path.getsize(os.path.join(backup_dir, name)) if backup_dir else None
    out['bytes_after'] = len(data)
    out['psnr'] = round(psnr, 2)

    if preview_path:
        max_h = 760
        scale = max_h / h
        left = pil_full.resize((int(w * scale), max_h), Image.LANCZOS)
        cw, ch = pil_crop.size
        right = pil_crop.resize((int(cw * scale), int(ch * scale)), Image.LANCZOS)
        canvas = Image.new('RGB', (left.width + right.width + 12, max(left.height, right.height)), (220, 40, 40))
        canvas.paste(left, (0, 0))
        canvas.paste(right, (left.width + 12, 0))
        from PIL import ImageDraw
        d = ImageDraw.Draw(canvas)
        lw = max(2, int(3 / scale))
        d.rectangle([crop[0] * scale, crop[1] * scale, crop[2] * scale, crop[3] * scale], outline=(220, 40, 40), width=lw)
        os.makedirs(os.path.dirname(preview_path), exist_ok=True)
        canvas.save(preview_path, 'JPEG', quality=88)
        out['preview'] = preview_path

    out['secs'] = round(time.time() - t0, 2)
    return out


def main():
    ap = argparse.ArgumentParser(description='Trim blank margins from Mushaf page WebPs.')
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument('--pages', default=os.path.join(root, 'pages'))
    ap.add_argument('--out', default=None, help='output dir (default: in-place in --pages)')
    ap.add_argument('--backup', default=None, help='dir to store untouched originals before overwrite')
    ap.add_argument('--preview', default=None, help='dir for before/after preview JPEGs')
    ap.add_argument('--start', type=int, default=1, help='first pdf_page number (1-based, inclusive)')
    ap.add_argument('--end', type=int, default=99999, help='last pdf_page number (inclusive)')
    ap.add_argument('--only', default=None, help='comma separated page numbers, e.g. 1,2,3')
    ap.add_argument('--pad', type=int, default=DEFAULTS['pad'])
    ap.add_argument('--quality', type=int, default=DEFAULTS['quality'])
    ap.add_argument('--method', type=int, default=DEFAULTS['method'])
    ap.add_argument('--ink-delta', type=int, default=DEFAULTS['ink_delta'])
    ap.add_argument('--dust-area', type=int, default=DEFAULTS['dust_area'])
    ap.add_argument('--dust-dim', type=int, default=DEFAULTS['dust_dim'])
    ap.add_argument('--dust-radius', type=int, default=DEFAULTS['dust_radius'])
    ap.add_argument('--edge-artifact-max-area', type=int, default=DEFAULTS['edge_artifact_max_area'])
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--dry-run', action='store_true', help='do not write crops/db; only plan (and preview)')
    ap.add_argument('--report', default=None, help='path for JSON report')
    args = ap.parse_args()

    src_dir = args.pages
    dst_dir = args.out or args.pages
    os.makedirs(dst_dir, exist_ok=True)

    files = sorted(f for f in os.listdir(src_dir) if f.lower().endswith('.webp'))
    files.sort(key=natural_page_no)
    only = set(int(x) for x in args.only.split(',')) if args.only else None
    picked = []
    for f in files:
        no = natural_page_no(f)
        if only is not None:
            if no not in only:
                continue
        elif not (args.start <= no <= args.end):
            continue
        picked.append(f)

    if not picked:
        print('no files selected')
        return 1

    cfg = dict(
        pad=args.pad, quality=args.quality, method=args.method,
        ink_delta=args.ink_delta, dust_area=args.dust_area,
        dust_dim=args.dust_dim, dust_radius=args.dust_radius,
        edge_artifact_max_area=args.edge_artifact_max_area,
        edge_touch=DEFAULTS['edge_touch'],
    )

    tasks = []
    for f in picked:
        src = os.path.join(src_dir, f)
        dst = os.path.join(dst_dir, f)
        prev = os.path.join(args.preview, f[:-5] + '.jpg') if args.preview else None
        tasks.append((src, dst, prev, args.backup, cfg, args.dry_run))

    results = []
    t0 = time.time()
    if args.workers <= 1:
        for t in tasks:
            results.append(process_one(t))
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(process_one, t) for t in tasks]
            for i, fut in enumerate(as_completed(futs), 1):
                results.append(fut.result())
                if i % 25 == 0 or i == len(futs):
                    print('done %d/%d' % (i, len(futs)), flush=True)

    results.sort(key=lambda r: natural_page_no(r['name']))
    dt = time.time() - t0

    cropped = [r for r in results if r.get('action') == 'crop']
    unchanged = [r for r in results if r.get('action') == 'unchanged']
    print('selected=%d cropped=%d unchanged=%d time=%.1fs' % (len(results), len(cropped), len(unchanged), dt))
    for r in unchanged:
        print('  unchanged:', r['name'], '-', r.get('skip') or r.get('action'))
    if cropped:
        trims = {k: [r['trim'][k] for r in cropped] for k in ('left', 'top', 'right', 'bottom')}
        for k, v in trims.items():
            print('  trim %-6s min=%d median=%d max=%d' % (k, min(v), int(np.median(v)), max(v)))
        widths = [r['new'][0] for r in cropped]
        heights = [r['new'][1] for r in cropped]
        print('  new width  min=%d max=%d | new height min=%d max=%d' % (min(widths), max(widths), min(heights), max(heights)))
        psnrs = [r['psnr'] for r in cropped if 'psnr' in r]
        if psnrs:
            print('  psnr min=%.2f mean=%.2f' % (min(psnrs), sum(psnrs) / len(psnrs)))
        if args.dry_run:
            il = sorted(r['name'] for r in cropped if r.get('ignored_edge'))
            print('  pages ignoring edge artifacts: %d' % len(il))
        ignored_big = [(r['name'], c) for r in results for c in r.get('ignored_edge', []) if c[4] >= 300]
        if ignored_big:
            print('  ignored edge comps with area>=300:', ignored_big[:10])

    if args.report:
        os.makedirs(os.path.dirname(os.path.abspath(args.report)), exist_ok=True)
        with open(args.report, 'w', encoding='utf-8') as fh:
            json.dump(dict(config=cfg, dry_run=args.dry_run, selected=len(results),
                           cropped=len(cropped), unchanged=len(unchanged),
                           results=results), fh)
        print('report:', args.report)
    return 0


if __name__ == '__main__':
    sys.exit(main())
