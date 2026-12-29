import os, math
from PIL import Image, ImageDraw, ImageFont

RAW_DIR = 'work/faiq_ul_bayan/raw_pages'
STRIP_DIR = 'work/faiq_ul_bayan/strips'
os.makedirs(STRIP_DIR, exist_ok=True)

# Pages 3 to 1450 are the 1,448 Quran pages
QURAN_START = 3
QURAN_END = 1450
PER_SHEET = 20

try:
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception:
    font = ImageFont.load_default()

pages = list(range(QURAN_START, QURAN_END + 1))
num_sheets = math.ceil(len(pages) / PER_SHEET)

for s_idx in range(num_sheets):
    batch = pages[s_idx * PER_SHEET : (s_idx + 1) * PER_SHEET]
    rows = []
    for pg in batch:
        im = Image.open(os.path.join(RAW_DIR, f'p{pg:04d}.webp')).convert('RGB')
        w, h = im.size
        # Top strip: y = 0% to 5.8%
        top = im.crop((0, 0, w, int(h * 0.058)))
        # Bottom strip: y = 92.2% to 98.8%
        bot = im.crop((0, int(h * 0.922), w, int(h * 0.988)))
        # Combine top + thin divider + bot horizontally or stacked
        # Stacked is super easy to read: [LABEL] | TOP (left half) | BOT (right half) -> or stacked 2 lines!
        # Let's stack TOP on top of BOT at 70% width (770px) so sheet stays compact (~920px wide x ~2200px tall)
        tw = 780
        th_top = int(top.height * (tw / w))
        th_bot = int(bot.height * (tw / w))
        top_r = top.resize((tw, th_top), Image.LANCZOS)
        bot_r = bot.resize((tw, th_bot), Image.LANCZOS)
        row_h = th_top + th_bot + 6
        row_img = Image.new('RGB', (tw + 150, row_h), (255, 255, 255))
        draw = ImageDraw.Draw(row_img)
        draw.rectangle([0, 0, 148, row_h], fill=(240, 244, 255))
        draw.text((8, row_h // 2 - 14), f"p.{pg:04d}", fill=(180, 0, 0), font=font)
        row_img.paste(top_r, (150, 0))
        draw.line([(150, th_top + 1), (tw + 150, th_top + 1)], fill=(200, 200, 200), width=1)
        row_img.paste(bot_r, (150, th_top + 3))
        draw.line([(0, row_h - 1), (tw + 150, row_h - 1)], fill=(0, 80, 180), width=2)
        rows.append(row_img)
    total_h = sum(r.height for r in rows)
    sheet = Image.new('RGB', (rows[0].width, total_h), (255, 255, 255))
    y = 0
    for r in rows:
        sheet.paste(r, (0, y))
        y += r.height
    out_path = os.path.join(STRIP_DIR, f'sheet_{s_idx+1:02d}_p{batch[0]:04d}_p{batch[-1]:04d}.webp')
    sheet.save(out_path, 'WEBP', quality=80, method=4)

print(f"Generated {num_sheets} contact sheets in {STRIP_DIR}")
