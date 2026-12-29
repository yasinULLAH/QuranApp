# Faiq-ul-Bayan Quran Studio — Progressive Chunked Data & Immersive Tilawat Upgrade

Extract this ZIP directly into your existing Faiq-ul-Bayan project folder (alongside your existing `pages/` folder of 1,459 WebP images) and replace `faiq_ul_bayan_quran_app.html`.

## What's Inside (Drop-In Only)
- `faiq_ul_bayan_quran_app.html` — Upgraded app with Progressive Chunked Data Engine (IndexedDB cache + auto-fetch), Selective Pack Manager, and **Immersive Full-Screen Tilawat Studio**.
- `data/manifest.json` — Master routing catalog (114 Surahs, 30 Juzs, 7 Manzils, 15 Sajdahs, 71 Editions, 1,459 PDF page map).
- `data/surahs/s001.json` .. `s114.json` — 114 per-Surah core chunks (Arabic Indo-Pak/Uthmani/Imlaei, Jalandhari Urdu, Sahih English, Transliteration, Urdu/English WBW, and full Morphology).
- `data/pdf_ocr/juz_01.json` .. `juz_30.json` + `special_pages.json` — 30 per-Juz verbatim Faiq-ul-Bayan PDF OCR packs (8,585 rows, 83,749 Shah Rafi-ud-Deen WBW cells, 1,398 margin markers).
- `data/editions/*.json` — 62 on-demand Ayah translation & tafsir packs.
- `data/wbw/*.json` — 7 extra on-demand WBW language packs (`ur` and `en` are already built into every Surah chunk).
- `data/search/search_core.json` & `roots_index.json` — Offline full-Quran 6,236-Ayah search & 1,652 Arabic roots concordance.
- `start_faiq_ul_bayan.py` — 1-click zero-dependency local server.

## How to Run (Zero Manual SQLite Upload)
1. **Recommended (Auto-Load Everything)**: Double-click or run `python3 start_faiq_ul_bayan.py` (or deploy this folder to any static web host like GitHub Pages / Netlify / Vercel / Cloudflare Pages). Every Surah, Edition, WBW language, PDF OCR Juz, and WebP page loads automatically on click and caches permanently in IndexedDB.
2. **Direct `file://` Open**: If you open `faiq_ul_bayan_quran_app.html` directly from disk, go to **Library → Connect `data/` Folder** once so chunks load automatically on demand without uploading a 200 MB SQLite file.
