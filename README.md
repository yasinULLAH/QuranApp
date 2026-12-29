# Faiq-ul-Bayan Quran Studio — Complete All-in-One Master Archive

## Downloads (Android APK & Portable Windows EXE)

> **Live Web App (PWA):** [https://yasinullah.github.io/QuranApp/](https://yasinullah.github.io/QuranApp/)

| Variant | Direct Download | Description |
| --- | --- | --- |
| **Live APK** *(Recommended daily driver)* | [Faiq-ul-Bayan-live.apk](https://github.com/yasinULLAH/QuranApp/releases/latest/download/Faiq-ul-Bayan-live.apk) | Thin shell pointing at GitHub Pages. Install once and forget — needs internet only on first launch, caches offline via the service worker, and updates itself automatically. |
| **Offline APK** *(Bundled)* | [Faiq-ul-Bayan-offline.apk](https://github.com/yasinULLAH/QuranApp/releases/latest/download/Faiq-ul-Bayan-offline.apk) | Full app + all 1,459 mushaf scans + JSON data packs bundled inside the APK. Works with no internet ever from first launch. Install newer versions over the old one to update (your data is kept). |
| **Portable Windows EXE** | [Faiq-ul-Bayan-portable.exe](https://github.com/yasinULLAH/QuranApp/releases/latest/download/Faiq-ul-Bayan-portable.exe) | Single portable Windows executable, no install required, runs offline from any folder or USB stick (`F11` toggles fullscreen). |
| **Checksums** | [SHA256SUMS.txt](https://github.com/yasinULLAH/QuranApp/releases/latest/download/SHA256SUMS.txt) | SHA-256 verification checksums for all release assets. |

### APK & Update Notes
- **Separate App Data:** Both APKs are signed with the same permanent release keystore (so each updates cleanly over its own older versions). The Live APK uses package ID `com.yasinullah.faiqulbayan.live` and the Offline APK uses `com.yasinullah.faiqulbayan`, so both can live side by side on the same phone — however their saved data is **not shared** between variants. Use the app's export/import if you switch.
- **GitHub Pages Cache:** GitHub Pages caches assets for roughly 10 minutes. If a new update is not visible yet in the Live APK, fully close and reopen the app once.
- **OEM Installer Tip (e.g., Infinix XOS):** If your phone installer hangs on "Installing..." for a valid zipaligned V2/V3-signed APK, temporarily turning off **Google Play Protect** during installation resolves it.
- **All Releases:** [github.com/yasinULLAH/QuranApp/releases](https://github.com/yasinULLAH/QuranApp/releases)

---

## What's Included in This Master ZIP
- **`index.html`** — Complete single-file mobile-first HTML5 Quran Studio web app (latest version).
- **`faiq_ul_bayan_quran_complete.sqlite`** — Full normalized FTS5 SQLite database (6,236 Ayat, 77,429 morphological words, 62 multilingual Ayah editions, 9 word-by-word languages, 1,447 verbatim PDF OCR pages with 8,585 rows & 83,749 Shah Rafi-ud-Deen رحمۃ اللہ علیہ word-by-word cells, 1,398 margin markers, and 12 special pages). **Not stored in git (exceeds GitHub's 100 MB file limit) — download it from the [v2.1 GitHub Release](https://github.com/yasinULLAH/QuranApp/releases/download/v2.1/faiq_ul_bayan_quran_complete.sqlite)** (210,460,672 bytes, SHA-256: `F79891873CB9C5A4613F85A0D822E10244E63B38FA690B8591BF04D3A71C2A88`).
- **`pages/`** — All **1,459** standardized RGB WebP Mushaf scans (`1100px` wide).
- **`source/faiq_ul_bayan.pdf`** — Original 1,459-page Archive.org source PDF.
- **`data/`** — Structured JSON datasets (`starter_data.json`, page index JSONs, verbatim PDF OCR wave JSONs, editions & metadata JSONs).
- **`scripts/`** — Reproducible Python build & digitization scripts + `template.html`.
- **`manifest.json`** & **`README.md`** — Package metadata and usage instructions.

## Quick Start
1. Extract this ZIP archive to any folder.
2. Open **`index.html`** in Chrome, Safari, Edge, or Firefox.
3. Download **`faiq_ul_bayan_quran_complete.sqlite`** from the [v2.1 GitHub Release](https://github.com/yasinULLAH/QuranApp/releases/download/v2.1/faiq_ul_bayan_quran_complete.sqlite) if it is not already in the folder, then in the **Library** tab select it to unlock 100% offline SQLite + FTS5 search.
4. In the **Mushaf** tab, attach the **`pages/`** folder to browse all 1,459 high-resolution Mushaf scans offline.

---

# Faiq-ul-Bayan (فائق البیان فی معانی کلمات القرآن) — Complete Multilingual Quran SQLite Database & WebP Archive

## Source Edition
- **Title**: *Faiq-ul-Bayan fi Ma'ani Kalimat-il-Quran* (آسان لفظی اور عام فہم اردو ترجمہ القرآن الکریم)
- **Word-by-Word Translation (لفظی ترجمہ)**: Maulana Shah Rafi-ud-Deen Dehlavi رحمۃ اللہ علیہ
- **Idiomatic Running Translation (بامحاورہ سلیس ترجمہ)**: Maulana Fateh Muhammad Khan Jalandhari رحمۃ اللہ علیہ
- **Publisher**: Pak Company, 17 Urdu Bazar, Lahore
- **Archive.org Source**: https://archive.org/details/quran-urdu-lafzi-tarjuma-faiq-ul-bayan

## Dataset Statistics
- **Total PDF Pages**: 1,459 (`1,447` Quran pages + `12` special pages: Cover, Title, Dua-e-Khatm-ul-Quran, 3 Awqaf pages, 6 Surah Fahrist pages)
- **Surahs**: 114 | **Ayat**: 6,236 | **Words**: 77,429 | **Juzs**: 30 | **Manzils**: 7 | **Sajdahs**: 15
- **Ayah Editions**: 62 scholar-verified multilingual translations, Arabic Tafsirs (Al-Muyassar & Al-Jalalayn), and 10+ transliteration systems (386,632 rows)
  - **Pakistan & India**: Urdu (Jalandhari default + Taqi Usmani + Mahmood-ul-Hassan), Roman Urdu (Maududi + Junagarhi), Pashto (Abdul Wali Khan + Zakaria Abulsalam), Punjabi (Shahmukhi/Gurmukhi + Roman), Sindhi (Amroti), Bengali (+ Roman), Hindi (+ Roman), Gujarati, Malayalam, Tamil, Telugu, Kannada, Marathi, Assamese
  - **World & Middle East**: Arabic (IndoPak, Uthmani, Imla'ei, Simple + Tafsir Al-Muyassar + Tafsir Al-Jalalayn), English (Sahih International, Taqi Usmani, Abdel Haleem, Yusuf Ali, Hilali & Khan), Persian, Turkish, Indonesian, Malay, French, Spanish, German, Russian, Chinese, Japanese, Korean, Portuguese, Italian, Swahili, Uzbek, Bosnian, Kurdish, Somali, Hausa, Dutch, Thai, Vietnamese, Albanian, Azerbaijani, Kazakh, Tajik, Uyghur
  - **Transliterations**: Standard Latin (`ara_quran_la`, `la1`, `la2`), English Phonetic (`en.transliteration`), Turkish (`tr.transliteration`), Russian Cyrillic (`ru.transliteration`), plus Roman Urdu, Roman Punjabi, Roman Hindi, Roman Bengali
- **Word-by-Word Languages**: 9 authentic scholar-verified languages (696,581 rows): Urdu (default), English, Bengali, Hindi, Indonesian, Turkish, Tamil, Persian, Ingush — plus per-word Uthmani/IndoPak/Imla'ei scripts, Latin WBW Transliteration, and full Arabic Morphology (Root, Lemma, POS, Grammatical Features)
- **WebP Images**: All 1,459 pages in `pages/` (`1100px` wide RGB WebP, `quality=75`, cover `quality=82`), standardized filenames encoding `pdf_page`, `juz`, `manzil`, `surah`, and `ayah` range.

## Normalized SQLite Schema (`faiq_ul_bayan_quran_complete.sqlite`)
Tables: `metadata`, `surahs`, `juzs`, `manzils`, `sajdahs`, `pdf_pages`, `ayats`, `ayah_page_map`, `words`, `editions`, `ayah_translations`, `word_translations`, `special_pages_content`.
Views: `v_surah_overview`, `v_ayah_full`, `v_word_full`.
Full-Text Search (FTS5): `fts_ayats`, `fts_words`.

## Example SQL Queries
```sql
-- 1. Look up Ayat al-Kursi (2:255) with its exact PDF page WebP & Urdu/English translations
SELECT verse_key, juz_number, manzil_number, pdf_page_start, start_webp, text_indopak, urdu_jalandhari_default, english_sahih
FROM v_ayah_full WHERE verse_key = '2:255';

-- 2. Get word-by-word meanings + roots + all 9 WBW languages for Surah Al-Fatiha 1:1
SELECT w.location, w.text_indopak, w.transliteration_latin, w.urdu_wbw_default, w.english_wbw, w.root_arabic, w.pos_tag
FROM words w WHERE w.verse_key = '1:1' ORDER BY w.word_position;

-- 3. Get Pashto, Punjabi, Sindhi, Roman Urdu, Bengali, and Arabic Tafsir for 1:2
SELECT e.language_name, e.author, t.text
FROM ayah_translations t
JOIN editions e ON e.edition_id = t.edition_id
JOIN ayats a ON a.ayah_id = t.ayah_id
WHERE a.verse_key = '1:2' AND e.language_code IN ('pus','pan','snd','urd_latn','ben','ar');

-- 4. Full-text search in Urdu or English
SELECT verse_key, urdu_jalandhari_default, english_sahih FROM fts_ayats WHERE fts_ayats MATCH 'رحمت' LIMIT 10;
```


## Verbatim Multimodal Vision PDF Extraction (v2.1 — 100% Scanned Pages Extracted)
Every single one of the **1,447 Quran body pages** (`p.0003`–`p.1449`) plus all **12 special pages** (`p.0001`, `p.0002`, `p.1450`–`p.1459`) was visually transcribed verbatim via multimodal vision (zero Tesseract, zero missing pages, zero Devanagari, zero replacement chars):
- **`pdf_rows`** (`8,585` rows): Exact printed row-by-row Arabic Quranic lines, Maulana Fateh Muhammad Jalandhari's printed Urdu lines, and Surah banners.
- **`pdf_word_by_word`** (`83,749` cells): **Maulana Shah Rafi-ud-Deen Dehlavi's رحمۃ اللہ علیہ exact printed word-by-word Urdu cells** in exact RTL page-and-row order.
- **`pdf_page_margins`** (`1,398` markers): Printed Ruku (`ع`), `وقف لازم`, Sajdah, and margin annotations.
- **FTS5 Search**: `fts_pdf_rows` and `fts_pdf_wbw` for instant millisecond search across the verbatim scanned PDF text!

```sql
-- Query Shah Rafi-ud-Deen's exact verbatim printed word-by-word cells on PDF page 5
SELECT row_number, cell_position, arabic_cell, urdu_shah_rafi_ud_deen
FROM pdf_word_by_word WHERE pdf_page = 5 ORDER BY row_number, cell_position;

-- Full-text search across Shah Rafi-ud-Deen's verbatim Urdu word-by-word meanings
SELECT pdf_page, arabic_cell, urdu_shah_rafi_ud_deen
FROM fts_pdf_wbw WHERE fts_pdf_wbw MATCH 'پروردگار' LIMIT 15;
```
