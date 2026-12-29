#!/usr/bin/env node
/*
 * FAIQ-UL-BAYAN QURAN STUDIO - offline web bundle assembler
 * Copyright (c) 2026 Yasin Ullah - Bannu Software Solutions
 *
 * Assembles the native-app web root (www/) for the Capacitor APK and the
 * Electron EXE: the app page, its PWA companion files, the vendored offline
 * libraries and the full mushaf + data packs.
 *
 * Usage: node .github/build/scripts/prepare-web.mjs <destination-dir>
 */
import fs from 'node:fs';
import path from 'node:path';
import process from 'node:process';

const destArg = process.argv[2];
if (!destArg) {
  console.error('usage: node prepare-web.mjs <destination-dir>');
  process.exit(1);
}

const root = process.cwd();
const dest = path.resolve(root, destArg);
const sourceHtml = path.join(root, 'index.html');

if (!fs.existsSync(sourceHtml)) {
  console.error(`ERROR: index.html not found at ${sourceHtml}`);
  process.exit(1);
}

fs.mkdirSync(dest, { recursive: true });

let html = fs.readFileSync(sourceHtml, 'utf8');
const originalLength = html.length;

/* ---------------------------------------------------------------------------
 * 1. Drop the PWA service-worker bootstrap. The native shells serve the app
 *    from inside the package and cannot use (nor need) a service worker.
 * ------------------------------------------------------------------------- */
const pwaScriptRe = /\s*<script\b[^>]*\bsrc\s*=\s*["'][^"']*pwa-register\.js[^"']*["'][^>]*>\s*<\/script>/gi;
if (pwaScriptRe.test(html)) {
  html = html.replace(pwaScriptRe, '');
  console.log('[prepare-web] removed PWA service-worker bootstrap (pwa-register.js)');
} else {
  console.log('[prepare-web] note: pwa-register.js script tag not found (already clean)');
}

/* ---------------------------------------------------------------------------
 * 2. Native-shell polish (all offline, no assets involved):
 *    - color-scheme so native scrollbars/form controls follow the theme
 *    - no rubber-band / pull-to-refresh while reading
 *    - no blue tap flash on touch devices
 * ------------------------------------------------------------------------- */
const injectedHead = [
  '<meta content="dark" name="color-scheme"/>',
  '<meta content="yes" name="mobile-web-app-capable"/>',
  '<style id="faiq-native-shell">',
  'html,body{overscroll-behavior:none;-webkit-tap-highlight-color:transparent}',
  '</style>',
].join('\n');

if (!html.includes('faiq-native-shell')) {
  if (!/<\/head>/i.test(html)) {
    console.error('ERROR: index.html has no </head> tag');
    process.exit(1);
  }
  html = html.replace(/<\/head>/i, `${injectedHead}\n</head>`);
}

/* ---------------------------------------------------------------------------
 * 3. Report anything that would still require the internet (fonts + audio
 *    streaming are allowed to be online; the app degrades gracefully).
 * ------------------------------------------------------------------------- */
const externalRefs = [...html.matchAll(/\b(?:src|href)\s*=\s*["']https?:\/\/[^"']+["']/gi)].map((m) => m[0]);
if (externalRefs.length > 0) {
  console.warn('[prepare-web] NOTE: online-only references kept in index.html (fonts / audio):');
  for (const ref of externalRefs) console.warn(`  ${ref}`);
} else {
  console.log('[prepare-web] verified: no external src/href references remain');
}

fs.writeFileSync(path.join(dest, 'index.html'), html, 'utf8');

/* ---------------------------------------------------------------------------
 * 4. Copy the small local assets referenced by the HTML/manifest so nothing
 *    404s inside the WebView.
 * ------------------------------------------------------------------------- */
const copyIfExists = (name) => {
  const from = path.join(root, name);
  if (!fs.existsSync(from)) return false;
  fs.copyFileSync(from, path.join(dest, name));
  return true;
};

const assets = ['manifest.json', 'favicon.ico', 'apple-touch-icon.png', 'offline.html', 'version.json', 'logo.png'];
for (const file of fs.readdirSync(root)) {
  if (/^icon(-maskable)?-\d+\.png$/i.test(file)) assets.push(file);
}

const copied = assets.filter(copyIfExists);
console.log(`[prepare-web] copied ${copied.length} root asset(s): ${copied.join(', ') || '(none)'}`);

/* ---------------------------------------------------------------------------
 * 5. Copy the heavy content packs so the app is 100% usable offline:
 *    - pages/  : all 1,459 mushaf scans
 *    - data/   : chunked Quran + WBW + OCR packs
 *    - vendor/ : lucide icons + sql.js runtime (vendored, no CDN)
 * ------------------------------------------------------------------------- */
function copyDir(srcName) {
  const from = path.join(root, srcName);
  if (!fs.existsSync(from)) {
    console.warn(`[prepare-web] WARNING: ${srcName}/ not found, skipped`);
    return 0;
  }
  const to = path.join(dest, srcName);
  fs.cpSync(from, to, { recursive: true });
  let count = 0;
  const walk = (dir) => {
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
      if (entry.isDirectory()) walk(path.join(dir, entry.name));
      else count += 1;
    }
  };
  walk(to);
  return count;
}

const packs = ['pages', 'data', 'vendor'].map((name) => [name, copyDir(name)]);
for (const [name, count] of packs) {
  console.log(`[prepare-web] ${name}/ -> ${count} file(s)`);
}

console.log(
  `[prepare-web] index.html ${(originalLength / 1024).toFixed(1)} KB -> ${(html.length / 1024).toFixed(1)} KB`,
);
console.log(`[prepare-web] offline web root ready at ${dest}`);
