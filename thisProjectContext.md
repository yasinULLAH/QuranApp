# Faiq-ul-Bayan Quran Studio — Complete Project Context (`thisProjectContext.md`)

> Hand this file to Gemini (or any AI coding assistant) for complete, instant context on the entire **Faiq-ul-Bayan Quran Studio** repository, its architecture, datasets, SQLite schema, offline PWA/WebP engine, Android/Windows native builds, CI/CD workflows, and standing rules.

---

## 1. Project Overview & Live URLs

- **App Name:** Faiq-ul-Bayan Quran Studio (`فائق البیان فی معانی کلمات القرآن`)
- **Author:** Yasin Ullah (Bannu Software Solutions)
- **GitHub Repo:** `https://github.com/yasinULLAH/QuranApp` (public, default branch `main`)
- **Live Web App (GitHub Pages PWA):** `https://yasinullah.github.io/QuranApp/`
- **Latest Release:** `v2.1.1` — `https://github.com/yasinULLAH/QuranApp/releases/tag/v2.1.1`
- **Large SQLite DB Release Asset (not in git):** `https://github.com/yasinULLAH/QuranApp/releases/download/v2.1/faiq_ul_bayan_quran_complete.sqlite` (`210,460,672` bytes, SHA-256 `F79891873CB9C5A4613F85A0D822E10244E63B38FA690B8591BF04D3A71C2A88`)
- **Source Edition:** *Faiq-ul-Bayan fi Ma'ani Kalimat-il-Quran* (Pak Company, 17 Urdu Bazar, Lahore — Archive.org: `https://archive.org/details/quran-urdu-lafzi-tarjuma-faiq-ul-bayan`)
  - Word-by-Word Urdu: **Maulana Shah Rafi-ud-Deen Dehlavi رحمۃ اللہ علیہ**
  - Idiomatic Urdu Translation: **Maulana Fateh Muhammad Khan Jalandhari رحمۃ اللہ علیہ**

### Published Release Artifacts (`v2.1.1`)
| Asset | Size | Description |
| --- | --- | --- |
| `Faiq-ul-Bayan-live.apk` | `412 KB` | Thin WebView APK (`com.yasinullah.faiqulbayan.live`) pointing to GitHub Pages. Self-updates via the site's service worker; caches offline after first launch. |
| `Faiq-ul-Bayan-offline.apk` / `Faiq-ul-Bayan-v2.1.1-offline.apk` | `128.8 MB` | Full offline bundled APK (`com.yasinullah.faiqulbayan`). Contains the web app, `data/`, all `1,459` `pages/*.webp` scans, and `vendor/`. Works in airplane mode on first launch. |
| `Faiq-ul-Bayan-portable.exe` | `182.9 MB` | Single portable Windows Electron EXE. No installer, runs from any folder/USB stick, 100% offline, starts fullscreen (`F11` toggles fullscreen). |
| `SHA256SUMS.txt` | `373 B` | SHA-256 verification checksums for all release assets. |

Both APKs are signed with the same permanent RSA 2048 release keystore (SHA-256 digest `f3cf07401ea587f2764cc190bf2a91ede17462e1802ab6bf145416ed69256e4b`), backed up privately outside this repo. Because the Live APK uses `.live`, both variants install side by side with **separate app data**.

---

## 2. Repository Directory Map

```text
QuranApp/
├── index.html                          # Primary single-file PWA (5 tabs, Tilawat Studio, ChunkStore, offline WebP downloader)
├── faiq_ul_bayan_quran_app.html        # Companion/standalone HTML build
├── manifest.json                       # PWA manifest (theme #065F46, bg #FCFBF7, standalone, portrait-primary)
├── sw.js                               # Service worker (precaches 1,700+ app/data/pages files, versioned pwa-cache-<APP_VERSION>)
├── pwa-register.js                     # Single-URL SW registration with safe reload cooldown & auto-update
├── offline.html                        # Offline navigation fallback
├── version.json                        # Monotonic PWA build version (unix timestamp + built_at)
├── logo.png                            # 1024x1024 flat Material app logo (emerald mushaf + gold ayah medallion)
├── social-preview.png                  # 1280x640 GitHub Social Preview banner
├── favicon.ico / apple-touch-icon.png / icon-72..512.png / icon-maskable-192,512.png
├── .nojekyll                           # Disables Jekyll on GitHub Pages
├── faiq_ul_bayan_quran_complete.sqlite # 200.71 MB full FTS5 SQLite DB (gitignored; hosted on GitHub Releases v2.1)
├── start_faiq_ul_bayan.py              # Local HTTP server launcher for zero-CORS desktop usage
├── build pwa make html app ... .pyw    # Reusable PWA builder GUI/script (re-run after app updates)
├── README.md                           # User-facing README with direct APK/EXE download table
├── README_CHUNKED_UPGRADE.md           # Notes on the progressive chunked data architecture
├── thisProjectContext.md               # This file (complete AI handoff context)
│
├── data/                               # 223 files, ~141.7 MB — Progressive JSON chunk engine
│   ├── manifest.json                   # Master index: surahs, juzs, manzils, sajdahs, editions, chunks map
│   ├── starter_data.json               # Embedded starter payload (~260 KB)
│   ├── metadata.json                   # Quran structural metadata
│   ├── page_numbers.json               # Printed vs PDF leaf mapping
│   ├── pages_list.json                 # Exact list + byte sizes of all 1,459 WebP scans (79 KB, powers ETA downloader)
│   ├── alquran_editions.json           # AlQuran.cloud editions metadata
│   ├── fawaz_editions.json             # Fawazahmed0 editions metadata
│   ├── surahs/                         # 114 files: s001.json .. s114.json (core Arabic + default Urdu/EN + WBW)
│   ├── editions/                       # 62 files: multilingual translations, tafsirs, transliterations
│   ├── wbw/                            # 9 WBW languages: bn, fa, hi, id, inh, ta, tr (+ ur/en built into surahs)
│   ├── pdf_ocr/                        # 30 juz files (juz_01.json .. juz_30.json) + special pages
│   └── search/                         # Prebuilt search core + 1,652 Arabic roots index
│
├── pages/                              # 1,459 RGB WebP Mushaf scans (1100px wide, 87.70 MB)
│                                       # Format: p0003_juz01_m01_s001_al-fatihah_a001-007.webp
├── source/
│   └── faiq_ul_bayan.pdf               # Original 1,459-page source PDF (46.77 MB)
├── vendor/                             # Offline JS/WASM libraries (~1 MB total)
│   ├── lucide.min.js                   # Lucide icon set
│   ├── sql-wasm.js                     # sql.js browser SQLite loader
│   └── sql-wasm.wasm                   # sql.js WebAssembly binary
├── scripts/
│   ├── template.html                   # Original HTML template used by build pipeline
│   ├── build_sqlite_and_zips.py        # Builds normalized SQLite DB + data packs
│   ├── upgrade_sqlite_with_pdf_ocr.py  # Injects verbatim multimodal vision OCR tables & FTS5
│   ├── crop_page_margins.py            # Image margin cropping for Mushaf scans
│   ├── fetch_corpus_p1.py              # Fetches Quranic corpus morphology data
│   ├── fetch_wbw.py                    # Fetches word-by-word translations
│   ├── make_strips.py                  # Strip slicing utility
│   ├── render_pages.py                 # Renders PDF pages to WebP
│   └── publish_datasets.py             # Stages & publishes archives to Kaggle and Google Drive
│
├── builds/                             # Native app build scaffolding (no third-party wrappers)
│   ├── last-built-pwa-version.txt      # Written by CI after a release to skip rebuilds when version.json is unchanged
│   ├── android-shell.sha256            # SHA-256 of builds/android/** so live APK is reused when shell is unchanged
│   ├── android/                        # Pure Android SDK WebView project (compileSdk 34, targetSdk 34, minSdk 24, JDK 17)
│   │   ├── build.gradle / settings.gradle / gradle.properties
│   │   └── app/
│   │       ├── build.gradle            # Product flavors: bundled & live; V1/V2/V3 signing; lint disabled
│   │       ├── proguard-rules.pro
│   │       └── src/main/
│   │           ├── AndroidManifest.xml
│   │           ├── java/com/yasinullah/faiqulbayan/MainActivity.java
│   │           └── res/ (drawable/ic_launcher.png, layout/activity_main.xml, values/{colors,strings,styles}.xml)
│   ├── electron/                       # Portable Windows EXE shell (Electron + electron-builder)
│   │   ├── package.json                # artifactName: Faiq-ul-Bayan-Portable.exe
│   │   ├── main.js                     # Privileged app://localhost scheme, fullscreen (F11), safe downloads
│   │   └── icon.png
│   └── build-scripts/
│       ├── prepare-app.mjs             # Copies app, data/, pages/, vendor/ into bundled Android or Electron dir
│       ├── shell-hash.mjs              # Computes/writes builds/android-shell.sha256
│       └── release-notes.mjs           # Generates release notes Markdown with download table & install notes
│
└── .github/workflows/
    ├── build-apk-exe.yml               # Dual-flavor APK + Portable EXE release pipeline (workflow_dispatch)
    └── publish-datasets.yml            # Kaggle & Google Drive (rclone) sync pipeline (workflow_dispatch)
```

---

## 3. Frontend Architecture (`index.html`)

The app is a self-contained, mobile-first HTML5/JS/CSS application with zero build step required.

### Primary Tabs (`<section id="tab-*">`)
1. **`tab-read` (Reader):** Multiple reading modes (`wbw`, `faiq`, `parallel`, `hifz`), script switching (`indopak` / `uthmani` / `imlaei`), font sizing, active multi-language translations, audio recitation player with reciter selection & auto-advance, bookmarks, and notes.
2. **`tab-mushaf` (Scanned Mushaf Viewer):** Side-by-side synchronized viewer showing the 1,459 high-resolution `pages/*.webp` scans + verbatim PDF OCR rows (`pdf_rows` + `pdf_word_by_word` cells). Supports zoom, full-screen lightbox, swipe/arrow navigation, Surah quick-jump, `Attach pages/ Folder` (`file://` fallback), and `Save All Offline` WebP cache button.
3. **`tab-search` (Search):** Instant search across Arabic (diacritic-stripped), Urdu, English, Arabic roots, Surah names, and direct verse keys (`2:255`). Uses full FTS5 when SQLite is loaded, or progressive `data/search/` index in chunked mode. Displays live `Searching...` state and result timing in `ms`.
4. **`tab-study` (Study / Hifz / Quiz):** Hifz tracking, Khatm Juz progress tracker, daily reading streak, and interactive WBW quiz.
5. **`tab-library` (Progressive Data Engine & Backups):**
   - Stats cards: Cached Surahs (`/114`), Cached Editions (`/62`), Cached Juz PDF OCR (`/30`), Reading Streak.
   - One-Click Offline Packs:
     - `Juz Amma (78–114)`
     - `Popular Surahs (Yasin, Kahf, Rahman, Mulk, ...)`
     - `Full Search + 1,652 Roots`
     - `All 114 Surahs Core`
     - `All 1,459 Mushaf Scans (87.7 MB)` — 6-worker concurrent downloader into Cache Storage (`faiq-webp-offline-v1`), driven by `data/pages_list.json`, resumable (skips already-cached files).
     - `Download Entire App Offline` — runs Core Data + Search/Roots + 114 Surahs + 30 Juz OCR + all 1,459 WebP scans.
   - Google/Material-standard progress panel (`#chunkProgressWrap`): live label, `%`, smooth progress bar, `X / Y items/pages`, `A / B MB`, throughput (`MB/s` or `/s`), `ETA mm:ss`, and Pause/Cancel.
   - Sub-tabs: **30 Juz Packs**, **62 Translations** (filterable), **9 WBW Languages**.
   - Advanced section: local `pages/` folder attach (`webkitdirectory`) and optional legacy `faiq_ul_bayan_quran_complete.sqlite` loader (`sql.js` WASM with `FileReader.onprogress` MB, `MB/s`, and ETA).
   - Bookmarks & Personal Study Notes with JSON Export/Import.

### Tilawat Studio Overlay
Immersive Moon+ Reader-style fullscreen overlay supporting modes (`flow`, `focus`, `scan`, `teleprompter`), themes (`ivory`, `oled`, `emerald`, `sepia`), auto-hide HUD, tap zones, pinch zoom on scans, OCR panel, brightness, font size, line height, and Hifz masking (`0` off, `1` hide Arabic, `2` hide translation).

### Local Persistence (`localStorage` keys)
- Reader/UI: `fb_theme`, `fb_surah`, `fb_mode`, `fb_script`, `fb_ar_size`, `fb_ur_size`, `fb_active_langs`, `fb_wbw_lang`, `fb_pdf_page`, `fb_last_read`
- Audio: `fb_reciter`, `fb_audio_auto`
- Study/Progress: `fb_bookmarks`, `fb_notes`, `fb_hifz_ayats`, `fb_hifz_style`, `fb_khatm_juz`, `fb_daily_log`, `fb_streak`, `fb_quiz_score`, `fb_quiz_best`
- Tilawat Studio: `fb_t_mode`, `fb_t_theme`, `fb_t_font`, `fb_t_line`, `fb_t_bright`, `fb_t_urdu`, `fb_t_eng`, `fb_t_wbw`

### Offline Caching Layers
1. **Service Worker (`sw.js`):** Precaches app shell, `data/`, `pages/`, and `vendor/` into `pwa-cache-<APP_VERSION>`. Old caches are pruned on `activate`; `SKIP_WAITING` triggers clean updates via `pwa-register.js`.
2. **IndexedDB (`ChunkStore`):** Stores dynamically fetched Surah, Edition, WBW, Juz OCR, and Search JSON chunks permanently for offline use.
3. **Cache Storage (`faiq-webp-offline-v1`):** Stores WebP Mushaf scans downloaded via `downloadAllWebpOffline()`. `renderPdfPage()` checks `state.webpBlobs` → `faiq-webp-offline-v1` → network `pages/${fname}`.

---

## 4. SQLite Database Schema (`faiq_ul_bayan_quran_complete.sqlite`)

Size: `210,460,672` bytes (`200.71 MB`). Normalized SQLite 3 database with FTS5 full-text search.

### Core Tables & Row Counts
| Table | Rows | Purpose & Key Columns |
| --- | ---: | --- |
| `surahs` | `114` | `surah_number` (PK), `name_arabic`, `name_urdu`, `name_english`, `meaning_english`, `revelation_place`, `revelation_order`, `bismillah_pre`, `ayah_count`, `word_count`, `juz_start/end`, `manzil_start/end`, `pdf_page_start/end`, `madani_page_start/end` |
| `juzs` | `30` | `juz_number` (PK), `name_arabic`, `start_verse_key`, `end_verse_key`, `pdf_page_start/end`, `ayah_count` |
| `manzils` | `7` | Manzil boundaries |
| `sajdahs` | `15` | `sajdah_number` (PK), `verse_key`, `surah_number`, `ayah_number`, `sajdah_type`, `pdf_page` |
| `pdf_pages` | `1,459` | `pdf_page` (PK), `printed_page`, `juz_number`, `manzil_number`, `surah_start/end`, `ayah_start/end`, `start_verse_key`, `end_verse_key`, `webp_filename` (UNIQUE), `webp_size_bytes`, `width_px`, `height_px` |
| `ayats` | `6,236` | `ayah_id` (PK), `verse_key` (UNIQUE), `surah_number`, `ayah_number`, `juz_number`, `manzil_number`, `hizb_number`, `rub_el_hizb_number`, `ruku_number`, `sajdah_number`, `madani_page`, `pdf_page_start/end`, `text_indopak`, `text_uthmani`, `text_imlaei`, `text_simple`, `urdu_jalandhari_default`, `english_sahih`, `transliteration_en`, `word_count` |
| `ayah_page_map` | `7,527` | `(ayah_id, pdf_page)` PK, `is_start_page`, `is_end_page` |
| `words` | `77,429` | `word_id` (PK), `ayah_id`, `verse_key`, `surah_number`, `ayah_number`, `word_position`, `location` (UNIQUE), `text_indopak/uthmani/imlaei`, `transliteration_latin`, `urdu_wbw_default`, `english_wbw`, `root_arabic`, `lemma_arabic`, `pos_tag`, `morphology_features` |
| `editions` | `71` | `edition_id` (PK), `slug` (UNIQUE), `scope`, `edition_type`, `language_code`, `language_name`, `script`, `region`, `author`, `source`, `is_default` |
| `ayah_translations` | `386,632` | `(ayah_id, edition_id)` PK, `text` (62 multilingual editions + Tafsirs + transliterations) |
| `word_translations` | `696,581` | `(word_id, language_code)` PK, `text` (9 WBW languages) |
| `pdf_rows` | `8,585` | Verbatim printed PDF rows: `pdf_row_id` (PK), `pdf_page`, `row_number`, `surah_banner`, `arabic_line`, `urdu_jalandhari_pdf_line`, `wbw_cell_count` |
| `pdf_word_by_word` | `83,749` | Verbatim Shah Rafi-ud-Deen printed WBW cells: `pdf_wbw_id` (PK), `pdf_row_id`, `pdf_page`, `row_number`, `cell_position`, `arabic_cell`, `urdu_shah_rafi_ud_deen` |
| `special_pages_content` | `12` | Cover, Title, Dua-e-Khatm-ul-Quran, 3 Awqaf pages, 6 Surah Fahrist pages |

### FTS5 Virtual Tables & Views
- **FTS5:** `fts_ayats` (`6,236`), `fts_words` (`77,429`), `fts_pdf_rows` (`8,585`), `fts_pdf_wbw` (`83,749`)
- **Views:** `v_ayah_full`, `v_pdf_page_full`, `v_surah_overview`, `v_word_full`

---

## 5. Native Builds & CI/CD Pipeline

### Android (`builds/android/`)
- Pure Android SDK native WebView shell (no Capacitor/WebToApp wrapper bars).
- `compileSdk 34`, `targetSdk 34`, `minSdk 24`, JDK 17, Gradle 8.7, `androidx.webkit:webkit:1.10.0`.
- Two Gradle `productFlavors`:
  - `bundled`: `com.yasinullah.faiqulbayan`, label `Faiq-ul-Bayan`, loads `https://appassets.androidplatform.net/assets/index.html` via `WebViewAssetLoader` (secure `https://` origin, NOT `file://`).
  - `live`: `com.yasinullah.faiqulbayan.live`, label `Faiq-ul-Bayan Live`, loads `https://yasinullah.github.io/QuranApp/index.html` with `LOAD_DEFAULT` cache mode.
- `MainActivity.java`: sticky immersive fullscreen (`LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES`, API 30+ `WindowInsetsController` + API 24–29 fallback), IME-only keyboard inset padding, cookies + third-party cookies enabled, selectable `Startup Error` screen with Copy Error button, renderer crash recovery, blob/data/http download handler, file chooser, double-back to exit.
- Release lint disabled (`checkReleaseBuilds false`) to avoid Maven Central HTTP 429 in CI.
- Permanent signing via GitHub Secrets: `KEYSTORE_BASE64`, `KEYSTORE_PASSWORD`, `KEY_ALIAS`, `KEY_PASSWORD`. V1, V2, and V3 signing schemes enabled and verified in CI with `zipalign -c 4`, `apksigner verify --min-sdk-version 21 --verbose --print-certs`, and SHA-256 certificate digest comparison against the keystore.

### Windows (`builds/electron/`)
- Electron + `electron-builder` portable x64 EXE (`Faiq-ul-Bayan-Portable.exe`).
- Uses privileged custom scheme `app://localhost` so `localStorage`, `IndexedDB`, `fetch`, and service workers behave like HTTPS offline.
- Starts fullscreen (`F11` toggles, `Esc` exits fullscreen), redirects external links to system browser, saves downloads into `Downloads/Faiq-ul-Bayan/`.

### GitHub Actions Workflows (`.github/workflows/`)
- Both workflows are configured as `workflow_dispatch:` (manual/approval-only, never auto-running on `push`).
- **`build-apk-exe.yml`:**
  1. `check-version`: compares `version.json` against `builds/last-built-pwa-version.txt`; skips rebuilding if unchanged unless `force: true`.
  2. `android-bundled`: prepares `index.html`, `data/`, `pages/`, `vendor/`, builds & verifies signed offline APK.
  3. `android-live`: checks `builds/android-shell.sha256`; reuses previous release's `Faiq-ul-Bayan-live.apk` if shell is unchanged (unless `rebuild_live_apk: true`).
  4. `windows-exe`: builds portable Windows EXE with bundled offline assets.
  5. `release`: publishes `Faiq-ul-Bayan-live.apk`, `Faiq-ul-Bayan-offline.apk`, `Faiq-ul-Bayan-v<ver>-offline.apk`, `Faiq-ul-Bayan-portable.exe`, and `SHA256SUMS.txt`.
  6. `record-version`: writes `builds/last-built-pwa-version.txt` and `builds/android-shell.sha256` with `[skip ci]`.
- **`publish-datasets.yml`:** Stages & syncs datasets to **Kaggle** (`KAGGLE_CREDENTIALS_JSON`) and/or **Google Drive** (`RCLONE_CONF_B64`) via `scripts/publish_datasets.py`. *(Secrets not yet added on this repo.)*

---

## 6. Available Expansion Packs in Sibling Project (`C:\phpserver\www\Al-Furqan-Studio-new`)

Inspected and ready to import if desired (not yet copied into `QuranApp`):
- `data/wbw/`: **43 WBW JSON languages** (`57.6 MB`), including `ps.json`, `ps-bannu.json`, `sd.json`, `pa.json`, `ur-roman.json`, `ml.json`.
- `data/tajweed_data/`: **6,200 per-ayah Tajweed JSON files** (`3.52 MB`).
- `quran_mufti_taqi_usmani_multilingual_all_csvs/`: **English Tafsir Ma'arif-ul-Quran** (`25.35 MB`) + Roman Urdu/Hindi/Punjabi/Bengali/Kashmiri.
- `data/datasets/`: `ur.kanzuliman.txt` (Ahmad Raza Khan), `ur.qadri.txt` (Tahir-ul-Qadri).
- `data/maktaba/`: `duas/`, `quran/`, `quran_ext/` (`465.6 MB`).

---

## 7. Standing Conventions for Future Edits

- **Bump `version.json` and `sw.js` `APP_VERSION`** after any app update (or re-run the PWA `.pyw` builder) so browsers update their SW cache and `build-apk-exe.yml` detects a real update.
- **Never commit a `.keystore`/`.jks` file** to this public repo.
- **Keep `data/pages_list.json` in sync** if any WebP scan in `pages/` is added, renamed, or replaced.
- **Test JS syntax** after editing `index.html` by extracting inline `<script>` blocks and running `node --check`.
- **Keep workflows `workflow_dispatch:`** (approval-only) and ask before triggering APK/EXE or Drive/Kaggle sync runs.
- **Do not add unnecessary comments** to code unless explicitly requested.
---

## Production Release Upgrade Log (2026-12-29 — Build `1798532400`)

> **Preservation Guarantee:** All original architecture, schemas, routes, 244 DOM IDs, and `localStorage` keys documented above remain 100% intact. This section documents all root-cause bug fixes, new modules, UI/UX upgrades, Service Worker hardening, and documentation deliverables added in the production release.

### 1. All 20 Root-Cause Bugs Fixed
1. **`btnClearChunkCache` Crash**: Replaced broken references to non-existent `confirmModalTitle` / `confirmModalBody` / `pendingConfirm` with the live `openConfirm(..., 'Clear Cache')` helper.
2. **`packEditionsList` Wrong Storage Key**: Corrected `fb_langs` to `fb_active_langs` so offline language pack toggles persist and synchronize with the Reader.
3. **`tReciterSelect` Wrong ID & Sync**: Replaced missing `audioReciter` reference with `reciterSelect` and added bidirectional sync between main audio bar and Tilawat overlay.
4. **Tilawat Missing Bismillah**: Replaced undefined `sm.bis` check with accurate `state.surah !== 1 && state.surah !== 9` rule.
5. **Tilawat Corrupting `fb_last_read`**: Routed Tilawat navigation through `recordLastRead()` so Continue Reading metadata stays structurally consistent.
6. **Z-Index Layering Conflict**: Re-architected z-index hierarchy so `#wordSheet` / `.sheet-backdrop` (`90`) and `#toast` (`100`) cleanly float above `#tilawatOverlay` (`65`).
7. **Double `Escape` Key Listener**: Unified all modal/sheet/overlay dismissal into a single layered `Escape` handler (Lightbox → Word Sheet → Confirm Modal → Settings → Tilawat Overlay).
8. **Double `renderReader()` Startup Race**: Eliminated redundant initial render; performs one clean startup render followed by conditional chunk-upgrade re-render.
9. **Async ChunkStore Support in `renderPdfTablePages()`**: Upgraded `renderPdfTablePages()` to `async` with `ChunkStore.loadPdfPage()` integration.
10. **Quiz Word Pool Expansion (`loadNextQuizWord`)**: Expanded quiz word sourcing to pool from SQLite, `ChunkStore.memCache.surahs`, active `__currentAyats`, and `STARTER_DATA`.
11. **Offline WBW Search (`runSearch`)**: Fixed `wbw` search scope to query both `rootsIndex` and cached Surah chunks in `ChunkStore`.
12. **Audio Speed & Media Session Sync**: Synchronized playback speed (`0.75x`–`1.5x`) and play/pause state across main Reader and Tilawat, and wired the native **Media Session API** for lock-screen and Bluetooth headset controls.
13. **Mushaf Split-Pane Tablet Rotation**: Added `@media (min-width: 1024px)` CSS rule forcing dual-pane visibility so rotating a tablet from portrait to landscape never leaves the Mushaf pane hidden.
14. **Tilawat Scan Offline WebP Cache**: Routed Tilawat `scan` mode through shared `resolveWebpUrl()` so downloaded pages in `faiq-webp-offline-v1` load seamlessly offline.
15. **Tilawat Flow Touch-Safe Scrolling**: Scoped `tStage` tap-to-navigate zones strictly to `focus` and `scan` modes so scrolling in `flow` / Teleprompter mode never triggers accidental jumps.
16. **Missing PWA `<head>` Links**: Verified `<link rel="manifest" href="./manifest.json">`, `<link rel="icon">`, `<link rel="apple-touch-icon">`, `<meta id="metaThemeColor">`, and local `./vendor/lucide.min.js` + `./vendor/sql-wasm.js` + `./pwa-register.js`.
17. **Library Tab Diagnostics Refresh**: `renderLibraryTab()` now refreshes `renderPackManager()`, live storage quota, cached chunk count, and offline WebP count.
18. **Backwards-Compatible Backup Export/Import**: Expanded JSON backup schema to include `dailyGoal`, `bookmarkTags`, `history`, and `tasbih` while preserving full backwards compatibility with legacy exports.
19. **Lightbox Zoom & Touch Gestures**: Added `+` / `-` / `Reset` zoom controls (`1x`–`3x`), double-tap zoom toggle, and left/right swipe page navigation.
20. **Service Worker (`sw.js`) Hardening**:
    - Bumped `APP_VERSION` to `1798532400` (`version.json` synced to `2026-12-29 13:20:00`).
    - Replaced simultaneous 1,717-file `Promise.all` precaching with fast 4-at-a-time batched core-shell precaching.
    - Added `faiq-runtime-v1` and `faiq-webp-offline-v1` cache-first/stale-while-revalidate strategies.
    - Fixed offline fetch fallback to return `offline.html` **only** for `request.mode === 'navigate'` HTML requests and `Response.error()` for JSON/WebP/asset requests.

### 2. New Modules & Mobile-First UI/UX Enhancements
- **Ayah of the Day & Daily Reading Goal Pill**: Deterministic daily verse card with jump-to-ayah plus customizable daily target (`fb_daily_goal`).
- **Hifz A–B Audio Loop Bar**: Loop any Surah verse range (`From`–`To`) for `1x`, `3x`, `5x`, `10x`, or `∞` repetitions in both Reader and Tilawat.
- **Study Hub Expanded to 6 Sub-Tabs**:
  - **Bookmark Tag Filters** (`fb_bookmark_tags`: *Favorite, Hifz, Dua, Tadabbur, Tafsir*).
  - **Hifz & Revision Tab** with **Recent Reading History** (`fb_history`) and Daily Goal controls.
  - **Digital Tasbih Counter & 12 Quranic Rabbana Duas Tab** (`fb_tasbih`) with presets, `33/99/100/∞` targets, haptic vibration, and one-tap verse jump.
- **PWA Install Banner & Manifest Shortcuts**: Native `beforeinstallprompt` install bar + 4 home-screen shortcuts (`#tilawat=1`, `#tab=mushaf`, `#tab=search`, `#tab=study`).
- **Deep-Link URL Hash Routing**: Direct URL routing for `#s=<surah>&a=<ayah>`, `#tab=<tab>&p=<page>`, and `#tilawat=1`.
- **Library Storage Diagnostics**: Live quota/cache inspection panel.
- **Redesigned `offline.html`**: Emerald Ivory & Midnight dark-mode branded bilingual (English + Urdu) offline fallback page.
- **Enhanced `pwa-register.js`**: Safe single-URL registration with 30s reload cooldown, `pwa-update-ready` custom event, and `window.__pwaRegistration`.

### 3. Additional `localStorage` Keys Added
- `fb_daily_goal` — Daily reading goal target, date, and verses-read count.
- `fb_bookmark_tags` — Map of verse keys to user-assigned tag categories.
- `fb_history` — Bounded recent reading history list.
- `fb_tasbih` — Selected Dhikr preset, current count, target cycle, and daily total.

### 4. Documentation Suite Delivered (4 Files)
1. `README.md` — Comprehensive bilingual (English & Urdu) GitHub documentation.
2. `CLIENT-README.md` — Pure, simple Urdu non-technical end-user handbook with onboarding, daily checklist, glossary, and exhaustive FAQ.
3. `FEATURES-REPORT.md` — 3-column table-based Comprehensive Feature & Module Report + System Highlights.
4. `thisProjectContext.md` — This complete engineering & architecture context file.

### 5. Author & Repository Metadata
- **Repository**: `https://github.com/yasinULLAH/QuranApp`
- **Live GitHub Pages**: `https://yasinullah.github.io/QuranApp/`
- **Developer**: Yasin Ullah — *Bannu Software Solutions* (WhatsApp: `0336-1593533`)

---

## Offline Completeness & UI Upgrade (Build `1798559123`)

### Downloads
- **Download Entire App Offline** now runs five explicit phases: Search + Roots → all 114 Surahs → all 62 translations/tafsirs → all 7 downloadable WBW packs (9 languages incl. built-in Urdu/English) → 30 Juz OCR packs (plus special pages) → all 1,459 Mushaf scans.
- Added **Download All** for every pack category: 30 Juz OCR, all translations/tafsirs, and all WBW languages, both inside each pack tab and as one-click buttons in the Complete Offline Install card.
- Added per-language/per-edition **download buttons directly inside the Word Analysis sheet, the Tilawat Tafsir/Translations panel, the Tilawat word panel, the Reader translation notice, the Reader PDF/OCR placeholder, and the language chips**.
- Scan downloader now retries failed pages and reports partial failures instead of silently skipping them.
- Added download concurrency guard, resumable pause handling, and clear step-by-step progress labels.

### Fixes
- `app://localhost` (Windows portable Electron build) is now treated as a fetchable local origin, so chunked data, editions, WBW packs, OCR, and scans load correctly in the EXE.
- Built-in bundled scans are detected and counted as offline (no redundant 88 MB re-download in the EXE).
- IndexedDB cache keys are only recorded after a successful write, so quota failures no longer show false "cached" states.
- Active edition, WBW, and Surah memory caches are trimmed to prevent memory spikes while downloading the entire library.

### UI / UX
- New **Complete Offline Install** hero card with per-category plan chips (Surahs, Translations, WBW, Juz OCR, Scans) and live progress bars.
- Redesigned Library stat cards, pack rows with Tafsir/Built-in badges, contextual Download All counts, and richer word-language rows.
- Confirmation sheet shows the total download size before starting the full offline install.
