# 📖 Faiq-ul-Bayan Quran Studio — فائق البیان فی معانی کلمات القرآن

> **An Offline-First, Mobile-First Word-by-Word Quran Study, Tafsir, Original Scanned Mushaf & Tilawat Studio (PWA)**  
> **آف لائن، موبائل فرسٹ لفظ بہ لفظ قرآن، تفسیر، اصل اسکین شدہ مصحف اور تلاوت اسٹوڈیو**

[![Live Demo](https://img.shields.io/badge/Live%20App-GitHub%20Pages-0B5E42?style=for-the-badge)](https://yasinullah.github.io/QuranApp/)
[![Repository](https://img.shields.io/badge/GitHub-yasinULLAH%2FQuranApp-1E293B?style=for-the-badge)](https://github.com/yasinULLAH/QuranApp)
[![PWA Ready](https://img.shields.io/badge/PWA-Installable%20%26%20Offline-B8860B?style=for-the-badge)](https://yasinullah.github.io/QuranApp/)

---

## 🌐 Language Navigation | زبان کا انتخاب

- **[🇬🇧 English Documentation (Complete Reference)](#-english-documentation)**
- **[🇵🇰 اردو دستاویزات (مکمل تفصیلی گائیڈ)](#-اردو-دستاویزات--مکمل-تعارف-اور-رہنمائی)**

---

# 🇬🇧 English Documentation

## 1. Overview & Vision

**Faiq-ul-Bayan Quran Studio** is a production-ready, zero-backend, offline-first Progressive Web App (PWA) built around the classical word-by-word Quran commentary *Faiq-ul-Bayan fi Ma'ani Kalimat-il-Quran* (**فائق البیان فی معانی کلمات القرآن**). Designed with a native-like mobile-first interface (Android/iOS feel with bottom navigation, gesture-friendly sheets, and safe-area support) and adaptive Material 3 tablet/desktop split-pane layouts, it unifies:

1. **Interactive Word-by-Word (WBW) Quran Reader** with Arabic text, Urdu & English word meanings, full verse translations, and linked scanned book pages.
2. **Original Scanned Mushaf Book Viewer** (1,704 high-resolution WebP pages) with Lightbox zoom, pinch/double-tap zoom, swipe navigation, and offline page caching.
3. **Distraction-Free Tilawat (Recitation) Studio** with 3 reading modes (*Focus Card*, *Continuous Flow / Teleprompter*, and *Original Scanned Book*), full audio controls, and Hifz A–B verse loop.
4. **Hifz & Revision Suite**, **Vocabulary Quiz**, **Spaced-Repetition Flashcards**, **Bookmarks with Tags**, **Personal Notes**, **Recent Reading History**, **Daily Reading Goal**, **Digital Tasbih Counter**, and **12 Quranic Rabbana Duas**.
5. **100% Offline Architecture** via compressed JSON chunks (`data/`), local SQLite WebAssembly (`sql.js`) fallback, IndexedDB persistence, and a smart Service Worker (`sw.js`).

---

## 2. Complete Module & Feature Reference (With Cross-Module Effects)

### 🏠 A. Reader Tab (`#tab=reader`)
- **Ayah of the Day & Daily Goal Banner**: Displays a deterministic daily Quranic verse with Arabic text, Urdu meaning, and one-tap jump to the exact Surah & Ayah. The **Daily Reading Goal pill** tracks verses read today against your customizable daily target (default 10 ayahs) and updates automatically as you navigate or recite.
- **Surah / Juz / Page Navigation**: Instant selectors for all 114 Surahs, 30 Juz (Paras), and exact Mushaf/Book pages, plus Previous/Next Surah buttons.
- **3 Reader View Modes**:
  - **Word-by-Word Cards (`wbw`)**: Displays each Arabic word as an interactive chip with Urdu/English meaning underneath. Tapping any word opens the **Word Inspector Sheet**.
  - **Translation View (`translation`)**: Clean verse-by-verse Arabic + full Urdu/English translations for focused reading.
  - **Original Book Table (`pdf-table`)**: Renders the exact tabular word-by-word breakdown synced with original scanned book pages via `ChunkStore.loadPdfPage()`.
- **Per-Ayah Quick Actions**: Bookmark (with tag support), Add/Edit Personal Note, Copy Verse (Arabic + translation), Share Deep-Link URL (`#s=2&a=255`), Play Audio from Ayah, View Linked Scanned Page, and Open in Tilawat Mode.
- **Hifz Audio Loop Bar**: Set **From Ayah**, **To Ayah**, and **Repeat Count** (`1x`, `3x`, `5x`, `10x`, `∞`) to loop any passage continuously with live iteration counter. Syncs seamlessly with Tilawat Mode and lock-screen Media Session controls.
- **Cross-Module Effect**: Reading any Surah updates `fb_last_read` (Continue Reading), increments `fb_daily_goal`, logs into `fb_history` (Recent Reading History), and highlights bookmarked/noted ayahs across Search, Study, and Tilawat.

### 📖 B. Original Scanned Mushaf Tab (`#tab=mushaf`)
- **Dual-Pane Responsive Viewer**: On desktop/landscape tablets (`>= 1024px`), displays the original scanned book page side-by-side with the interactive WBW breakdown. On mobile/portrait, switches cleanly between Scan View and Text View—and automatically restores split-pane visibility on device rotation.
- **Lightbox Zoom Viewer**: Tap any scanned page to open full-screen zoom with `+` / `-` / `Reset` controls (`1x` to `3x`), double-tap zoom toggle, and left/right swipe gestures.
- **Offline WebP Resolution**: Automatically serves cached pages from `faiq-webp-offline-v1` when offline via `resolveWebpUrl()`, falling back gracefully to network when online.
- **Cross-Module Effect**: Jumping to a book page from Reader, Search, or Tilawat syncs the exact page number across the Mushaf viewer and updates reading history.

### 🕌 C. Distraction-Free Tilawat Overlay (`#tilawat=1`)
- **3 Immersive Recitation Modes**:
  - **Focus Card (`focus`)**: One ayah at a time with large customizable calligraphy, tap-left/right navigation zones, and optional WBW reveal.
  - **Continuous Flow / Teleprompter (`flow`)**: Smooth auto-scrolling recitation with adjustable WPM/speed slider and touch-safe scrolling (tap zones disabled so scrolling never triggers accidental jumps).
  - **Original Scanned Book (`scan`)**: Full-screen scanned Mushaf pages with offline WebP cache support.
- **Smart Bismillah Rendering**: Automatically displays *Bismillah-ir-Rahman-ir-Rahim* before every Surah except Surah Al-Fatiha (1, where it is Ayah 1) and Surah At-Tawbah (9).
- **Synchronized Audio & Reciter Engine**: Full reciter selector (`reciterSelect` ↔ `tReciterSelect` bidirectional sync), playback speed (`0.75x`–`1.5x`), Play/Pause, Next/Previous Ayah, and Hifz Loop integration.
- **Lock-Screen Media Session API**: Displays Surah name, Ayah number, and reciter on Android/iOS lock screens and Bluetooth headsets with hardware Play/Pause/Prev/Next support.
- **Cross-Module Effect**: Tapping any word inside Tilawat opens the **Word Inspector Sheet** cleanly above the overlay (`z-index: 90` over `65`). Closing via `Escape` or Back closes only the topmost layer (Word Sheet first, then Tilawat). Every ayah recited updates `fb_last_read` via `recordLastRead()` and advances your Daily Goal.

### 🔍 D. Deep Search Tab (`#tab=search`)
- **Multi-Scope Search**: Search across **All**, **Arabic Text**, **Urdu Translation**, **English Translation**, **Word-by-Word & Roots (`wbw`)**, and **Personal Notes**.
- **Root & Cached Surah Indexing**: Searches both `rootsIndex` and all cached Surah chunks in `ChunkStore` for instant offline WBW matches.
- **Direct Jump**: Tapping any search result jumps straight to the exact Surah and Ayah in Reader (or Mushaf) and highlights the matched verse.

### 🎓 E. Study & Worship Hub (`#tab=study`)
Organized into 6 clean sub-tabs:
1. **Bookmarks (`bookmarks`)**: Filter saved verses by custom **Tags** (*All*, *Favorite*, *Hifz*, *Dua*, *Tadabbur*, *Tafsir*), jump directly to any verse, or remove bookmarks.
2. **Notes (`notes`)**: Manage personal reflections and tafsir notes attached to specific ayahs.
3. **Vocabulary Flashcards (`vocab`)**: Spaced-repetition deck built from words you save in the Word Inspector, with flip animation and mastery tracking.
4. **Word Meaning Quiz (`quiz`)**: Interactive multiple-choice quiz pulling words from SQLite, cached Surah chunks, the active Surah, and `STARTER_DATA`, with live streak and accuracy score.
5. **Hifz & Revision (`hifz`)**: Track memorization progress across Surahs/Juz, view recent reading history (`fb_history`), adjust your Daily Reading Goal target, and launch quick Hifz audio loops.
6. **Tasbih & Quranic Duas (`tasbih`)**:
   - **Digital Tasbih Counter** with preset Dhikr (*SubhanAllah*, *Alhamdulillah*, *Allahu Akbar*, *Astaghfirullah*, *Durood Sharif*), target cycles (`33` / `99` / `100` / `∞`), vibration haptic feedback, and persistent daily total (`fb_tasbih`).
   - **12 Authentic Quranic Rabbana Duas** with Arabic text, Urdu & English translations, Surah:Ayah reference, and one-tap jump to read in context.

### 📚 F. Library, Packs & Offline Manager (`#tab=library`)
- **Offline Language & Translation Packs**: Toggle active translation editions (`fb_active_langs`) and download/manage offline packs cleanly.
- **Offline Mushaf Page Downloader**: Download scanned WebP book pages by Juz or full Mushaf into `faiq-webp-offline-v1` with live progress bar and cancellation.
- **Storage Diagnostics Panel**: Displays live storage usage (quota, cached chunks, offline WebP count) and safe one-click **Clear Chunk Cache** (with confirmation dialog).
- **SQLite Database Import (`sql.js`)**: Optionally load a local `.sqlite` / `.db` file directly in the browser for complete standalone offline operation.
- **Full JSON Backup & Restore**: Export/Import all user data (bookmarks, bookmark tags, notes, vocabulary, quiz stats, Hifz progress, daily goal, reading history, Tasbih state, and preferences) as a single portable `.json` file—100% backwards-compatible with older backups.

### 🎨 G. Themes, Typography & Mobile-First UX
- **4 Reading Themes**: *Emerald Ivory (Light)*, *Warm Parchment (Sepia)*, *Midnight Emerald (Dark)*, and *AMOLED Pitch Black* — dynamically updating `<meta name="theme-color">`.
- **Custom Typography**: Choose from *Amiri*, *Amiri Quran*, *Scheherazade New*, *Noto Naskh Arabic*, *IBM Plex Sans Arabic*, and *Noto Nastaliq Urdu*, with independent Arabic & translation font-size sliders.
- **PWA Install Banner & App Shortcuts**: Native install prompt (`beforeinstallprompt`) + 4 long-press home-screen shortcuts (*Tilawat*, *Mushaf*, *Search*, *Study*).
- **Deep-Link URL Hash Routing**: Share or bookmark exact locations using `#s=2&a=255`, `#tab=mushaf&p=10`, `#tilawat=1&s=36&a=1`, etc.

---

## 3. Keyboard Shortcuts (Desktop & Tablet)

| Shortcut | Action |
|---|---|
| `Escape` | Closes the topmost active layer (Lightbox → Word Sheet → Confirm Modal → Settings → Tilawat Overlay) |
| `ArrowLeft` / `ArrowRight` | Navigate Previous/Next Ayah in Focus Tilawat or Previous/Next Page in Lightbox/Mushaf |
| `Space` | Play / Pause audio recitation (when not typing in an input) |
| `/` | Focus Search input |
| `+` / `-` / `0` | Zoom In / Zoom Out / Reset Zoom in Lightbox |

---

## 4. Architecture & Offline Storage

- **Frontend**: Zero-build single-file HTML5 + Vanilla ES6+ JavaScript + Embedded Tailwind CSS (`#tailwind-css`) + Local `vendor/lucide.min.js` + Local `vendor/sql-wasm.js`.
- **Service Worker (`sw.js`)**:
  - Versioned shell cache (`faiq-shell-v1798532400`) using safe 4-at-a-time batched precaching so mobile installs never stall.
  - Runtime cache (`faiq-runtime-v1`) for on-demand JSON chunks & assets.
  - Dedicated offline Mushaf cache (`faiq-webp-offline-v1`) for downloaded WebP book pages.
  - Safe fetch fallback: returns `offline.html` **only** for HTML navigation requests and `Response.error()` for JSON/WebP/API requests (preventing JSON parse crashes offline).
- **LocalStorage Keys**: `fb_theme`, `fb_ar_size`, `fb_tr_size`, `fb_ar_font`, `fb_active_langs`, `fb_last_read`, `fb_bookmarks`, `fb_bookmark_tags`, `fb_notes`, `fb_vocab`, `fb_quiz_stats`, `fb_hifz`, `fb_daily_goal`, `fb_history`, `fb_tasbih`, `fb_reciter`, `fb_audio_speed`, `fb_view_mode`.

---

## 5. Deployment & Local Setup

1. Clone or download the repository:
   ```bash
   git clone https://github.com/yasinULLAH/QuranApp.git
   ```
2. Place the release files (`index.html`, `sw.js`, `manifest.json`, `offline.html`, `pwa-register.js`, `version.json`) in your web root alongside `vendor/`, `data/`, `pages/`, and app icons (`icon-192.png`, `icon-512.png`, `apple-touch-icon.png`, `favicon.ico`).
3. Serve over HTTPS or `localhost` (required for Service Worker & PWA installation):
   ```bash
   python3 -m http.server 8080
   ```
4. Open `http://localhost:8080` or deploy directly to **GitHub Pages** (`https://yasinullah.github.io/QuranApp/`).

---

<br>

# 🇵🇰 اردو دستاویزات — مکمل تعارف اور رہنمائی

## ۱۔ ایپ کا تعارف اور مقصد

**فائق البیان قرآن اسٹوڈیو (Faiq-ul-Bayan Quran Studio)** ایک جدید، مکمل آف لائن اور موبائل فرسٹ قرآنی ویب ایپ (PWA) ہے جو معروف لفظ بہ لفظ قرآنی لغت و تفسیر **فائق البیان فی معانی کلمات القرآن** پر مبنی ہے۔ اسے خاص طور پر موبائل فون، ٹیبلیٹ اور کمپیوٹر تینوں پر نہایت آسان، خوبصورت اور تیز رفتار استعمال کے لیے ڈیزائن کیا گیا ہے۔

اس ایپ میں قرآنِ مجید کا **لفظ بہ لفظ ترجمہ**، **اصل اسکین شدہ کتابی صفحات (مصحف)**، **تلاوت اسٹوڈیو**، **حفظ آڈیو لوپ**، **تسبیح اور قرآنی دعائیں**، **الفاظ کا کوئز** اور **مکمل آف لائن بیک اپ** سب کچھ ایک ہی جگہ موجود ہے۔

---

## ۲۔ تمام ماڈیولز، فیچرز اور ان کا باہمی اثر

### 🏠 الف) ریڈر (Reader) — قرآن پڑھنے کا مرکزی صفحہ
- **آج کی آیت اور روزانہ ہدف (Ayah of the Day & Daily Goal)**: ہر روز ایک منتخب قرآنی آیت مع ترجمہ سامنے آتی ہے جس پر کلک کر کے سیدھا اس سورت اور آیت پر جایا جا سکتا ہے۔ اوپر موجود **روزانہ ہدف (Daily Goal)** آپ کی روزانہ پڑھی گئی آیات خودکار طور پر گنتا ہے۔
- **سورت، پارہ اور صفحہ انتخاب**: تمام ۱۱۴ سورتوں، ۳۰ پاروں اور کتابی صفحات تک فوری رسائی۔
- **پڑھنے کے ۳ انداز**:
  1. **لفظ بہ لفظ کارڈز (Word-by-Word)**: ہر عربی لفظ کے نیچے اس کا اردو اور انگریزی معنی الگ کارڈ میں نظر آتا ہے۔ کسی بھی لفظ پر کلک کرنے سے **لفظ کی مکمل تفصیل (Word Inspector)** کھل جاتی ہے۔
  2. **ترجمہ موڈ (Translation)**: عربی آیت اور مکمل بامحاورہ ترجمہ سکون سے پڑھنے کے لیے۔
  3. **اصل کتابی جدول (Book Table)**: اصل کتاب کے صفحے کے عین مطابق لفظ بہ لفظ جدول۔
- **ہر آیت کے فوری بٹن**: بُک مارک (ٹیگز کے ساتھ)، ذاتی نوٹ لکھنا، آیت کاپی کرنا، لنک شیئر کرنا، تلاوت سننا، اصل اسکین شدہ صفحہ دیکھنا اور تلاوت موڈ میں کھولنا۔
- **حفظ آڈیو لوپ (Hifz Loop)**: کسی بھی آیت سے کسی بھی آیت تک (`From Ayah` تا `To Ayah`) منتخب کر کے ۱، ۳، ۵، ۱۰ مرتبہ یا مسلسل (`∞`) دہرانے کی سہولت۔
- **ایپ کے دیگر حصوں پر اثر**: آپ جو بھی سورت پڑھتے ہیں وہ خودکار طور پر **آخری پڑھی گئی جگہ (Continue Reading)**، **حالیہ مطالعہ (History)** اور **روزانہ ہدف** میں محفوظ ہو جاتی ہے۔

### 📖 ب) اصل اسکین شدہ مصحف (Mushaf Viewer)
- **اصل کتاب کے ۱۷۰۴ اسکین شدہ صفحات**: موبائل پر مکمل اسکرین میں اور ٹیبلیٹ/کمپیوٹر پر ایک طرف اصل صفحہ اور دوسری طرف لفظ بہ لفظ ترجمہ بیک وقت دیکھیں۔
- **زوم لائٹ باکس (Lightbox Zoom)**: صفحے پر کلک کر کے اسے بڑا (`+` / `-` / `Reset`) کریں، ڈبل ٹیپ سے زوم کریں اور انگلی سے بائیں/دائیں سلائیڈ کر کے صفحے پلٹیں۔
- **آف لائن صفحات**: ایک بار ڈاؤن لوڈ کیے گئے صفحات بغیر انٹرنیٹ کے بھی فوری کھلتے ہیں۔

### 🕌 ج) تلاوت اسٹوڈیو (Tilawat Mode)
- **تلاوت کے ۳ پُرسکون انداز**:
  1. **فوکس کارڈ (Focus Card)**: ایک وقت میں ایک آیت بڑے اور واضح خط میں۔
  2. **مسلسل فلو / ٹیلی پرامپٹر (Flow)**: خودکار اسکرولنگ کے ساتھ رفتار کم یا زیادہ کرنے کی سہولت۔
  3. **اصل اسکین شدہ کتاب (Scan)**: بغیر کسی رکاوٹ کے فل اسکرین مصحف کی تلاوت۔
- **مکمل آڈیو اور قاری کنٹرول**: قاری کا انتخاب، آواز کی رفتار (`0.75x` تا `1.5x`) اور لاک اسکرین (موبائل بند اسکرین) پر بھی پلے/پاز کنٹرول۔
- **بسم اللہ کا درست نظام**: سورۃ الفاتحہ اور سورۃ التوبہ کے علاوہ ہر سورت کے شروع میں خودکار طور پر بسم اللہ دکھائی دیتی ہے۔
- **لفظ کی تفصیل**: تلاوت کے دوران بھی کسی لفظ پر کلک کریں تو معنی اوپر کھل جاتے ہیں اور بند کرنے پر آپ واپس وہیں تلاوت میں رہتے ہیں۔

### 🔍 د) گہری تلاش (Deep Search)
- **۶ حصوں میں تلاش**: مکمل قرآن، عربی متن، اردو ترجمہ، انگریزی ترجمہ، لفظ بہ لفظ معانی/مادہ (Roots) اور آپ کے ذاتی نوٹس میں فوری تلاش۔
- کسی بھی نتیجے پر کلک کرتے ہی ایپ سیدھا اس آیت پر لے جاتی ہے۔

### 🎓 ہ) اسٹڈی اور عبادت ہب (Study Hub)
اس سیکشن میں ۶ ذیلی حصے ہیں:
1. **بُک مارکس (Bookmarks)**: پسندیدہ آیات کو ٹیگز (*پسندیدہ، حفظ، دعا، تدبر، تفسیر*) کے ساتھ محفوظ اور فلٹر کریں۔
2. **ذاتی نوٹس (Notes)**: آیات پر لکھے گئے اپنے تمام نوٹس ایک جگہ دیکھیں اور ترمیم کریں۔
3. **الفاظ کے فلیش کارڈز (Vocabulary Flashcards)**: مشکل قرآنی الفاظ محفوظ کر کے بار بار دہرائیں۔
4. **الفاظ کا کوئز (Word Meaning Quiz)**: قرآنی الفاظ کے معانی کا دلچسپ امتحان مع اسکور اور تسلسل (Streak)۔
5. **حفظ اور دہرائی (Hifz & Revision)**: حفظ کی پیش رفت، حالیہ پڑھی گئی سورتوں کی تاریخ اور روزانہ ہدف کی ترتیب۔
6. **تسبیح اور ۱۲ قرآنی ربنا دعائیں (Tasbih & Duas)**:
   - **ڈیجیٹل تسبیح**: سبحان اللہ، الحمد للہ، اللہ اکبر، استغفراللہ اور درود شریف کے ساتھ ۳۳/۹۹/۱۰۰ ہدف، وائبریشن اور روزانہ مجموعی گنتی۔
   - **۱۲ مستند قرآنی دعائیں (ربنا)**: عربی، اردو اور انگریزی ترجمے کے ساتھ اور ایک کلک میں اصل آیت تک رسائی۔

### 📚 و) لائبریری، آف لائن پیک اور بیک اپ (Library)
- **آف لائن پیک مینیجر**: اردو/انگریزی تراجم اور اصل مصحف کے صفحات پارہ وار یا مکمل طور پر آف لائن محفوظ کریں۔
- **اسٹوریج کی صورتحال**: دیکھیں کہ فون میں کتنی جگہ استعمال ہو رہی ہے اور ضرورت پڑنے پر کیش (Cache) محفوظ طریقے سے صاف کریں۔
- **بیک اپ اور بحالی (Backup & Restore)**: اپنے تمام بُک مارکس، نوٹس، حفظ، تسبیح اور ترتیبات کو ایک فائل میں محفوظ کریں اور کسی بھی نئے فون پر واپس بحال کر لیں۔

---

## 👨‍💻 Author & Support | مصنف اور رابطہ

- **Developer**: Yasin Ullah — *Bannu Software Solutions*
- **GitHub Repository**: [https://github.com/yasinULLAH/QuranApp](https://github.com/yasinULLAH/QuranApp)
- **Live Web App**: [https://yasinullah.github.io/QuranApp/](https://yasinullah.github.io/QuranApp/)
- **WhatsApp Support**: `0336-1593533`

---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
