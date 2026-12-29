import os, time, pypdfium2 as pdfium
from concurrent.futures import ProcessPoolExecutor
from PIL import Image, ImageDraw

PDF_PATH = 'work/faiq_ul_bayan/faiq_ul_bayan.pdf'
OUT_DIR = 'work/faiq_ul_bayan/raw_pages'
os.makedirs(OUT_DIR, exist_ok=True)

def render_chunk(args):
    start_pg, end_pg = args
    doc = pdfium.PdfDocument(PDF_PATH)
    done = 0
    total_bytes = 0
    for pg in range(start_pg, end_pg + 1):
        out = os.path.join(OUT_DIR, f'p{pg:04d}.webp')
        if os.path.exists(out) and os.path.getsize(out) > 1000:
            total_bytes += os.path.getsize(out)
            done += 1
            continue
        page = doc[pg - 1]
        w, h = page.get_size()
        scale = 1100.0 / max(w, 1)
        bmp = page.render(scale=scale)
        pil = bmp.to_pil()
        if pg == 1:
            img = pil.convert('RGB')
            img.save(out, 'WEBP', quality=82, method=4)
        else:
            img = pil.convert('RGB')
            img.save(out, 'WEBP', quality=75, method=4)
        total_bytes += os.path.getsize(out)
        done += 1
    return done, total_bytes

if __name__ == '__main__':
    t0 = time.time()
    doc = pdfium.PdfDocument(PDF_PATH)
    total = len(doc)
    doc.close()
    mid = total // 2
    chunks = [(1, mid), (mid + 1, total)]
    with ProcessPoolExecutor(max_workers=2) as ex:
        res = list(ex.map(render_chunk, chunks))
    tot_done = sum(r[0] for r in res)
    tot_mb = sum(r[1] for r in res) / (1024 * 1024)
    print(f"RENDER COMPLETE: {tot_done}/{total} pages, {tot_mb:.2f} MB in {time.time()-t0:.1f}s")
