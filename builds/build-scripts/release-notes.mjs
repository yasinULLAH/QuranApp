import fs from 'node:fs';

const repo = process.env.REPO;
const versionName = process.env.VERSION_NAME;
const versionCode = process.env.VERSION_CODE;
const pwaVersion = process.env.PWA_VERSION;
const commitSha = process.env.COMMIT_SHA;
const changesFile = process.env.CHANGES_FILE;
const outFile = process.env.RELEASE_NOTES_FILE;

const tag = `v${versionName}`;
const base = `https://github.com/${repo}/releases/download/${tag}`;
const changes = fs.existsSync(changesFile) ? fs.readFileSync(changesFile, 'utf8').trim() : '- Updated build.';

const notes = `## Faiq-ul-Bayan Quran Studio ${tag}

Built from commit \`${commitSha}\` (versionCode \`${versionCode}\`, PWA version \`${pwaVersion}\`).

### Downloads

| File | Description |
| --- | --- |
| [**Faiq-ul-Bayan-live.apk**](${base}/Faiq-ul-Bayan-live.apk) | **Live APK (Recommended daily driver)** — Install once and forget. Needs internet only for the first launch; afterwards the app's service worker caches everything for offline use and updates itself automatically. |
| [**Faiq-ul-Bayan-v${versionName}-offline.apk**](${base}/Faiq-ul-Bayan-v${versionName}-offline.apk) | **Offline APK (Bundled)** — Full app + all 1,459 mushaf scans + JSON data packs inside the file. Works with no internet ever from first launch. Install newer versions over the old one to update (your data is kept). |
| [**Faiq-ul-Bayan-Portable.exe**](${base}/Faiq-ul-Bayan-Portable.exe) | **Portable Windows EXE** — Single file for Windows, no install, runs from any folder or USB stick, fully offline. Press \`F11\` to toggle fullscreen. |
| [**SHA256SUMS.txt**](${base}/SHA256SUMS.txt) | SHA-256 checksums to verify every download. |

> **Full SQLite Database (optional, 210 MB):** Download \`faiq_ul_bayan_quran_complete.sqlite\` from the [v2.1 release](https://github.com/${repo}/releases/download/v2.1/faiq_ul_bayan_quran_complete.sqlite) and attach it in the **Library** tab for instant FTS5 search.

### Important Notes

- **Separate App Data:** Both APKs are signed with the same permanent release keystore (so each updates itself cleanly over its own older versions). Because the Live APK uses package ID \`com.yasinullah.faiqulbayan.live\` and the Offline APK uses \`com.yasinullah.faiqulbayan\`, they can be installed side by side, and their saved data is **not shared** between variants. Use the app's export/import if you switch variants.
- **GitHub Pages Cache:** The Live APK pulls updates from GitHub Pages, which caches assets for roughly 10 minutes. If a new update is not visible yet, fully close and reopen the app once.
- **Infinix XOS / OEM Installer Tip:** If an OEM phone installer hangs on "Installing..." for a valid zipaligned V2/V3-signed APK, temporarily turning off **Google Play Protect** during installation resolves it.

### Changes

${changes}
`;

fs.writeFileSync(outFile, notes, 'utf8');
console.log(`Generated release notes at ${outFile}`);
