import fs from 'node:fs';
import path from 'node:path';

const target = process.argv[2];
if (target !== 'android' && target !== 'electron') {
    console.error('Usage: node builds/build-scripts/prepare-app.mjs <android|electron>');
    process.exit(1);
}

const root = process.cwd();
const dest = target === 'android'
    ? path.join(root, 'builds', 'android', 'app', 'src', 'bundled', 'assets')
    : path.join(root, 'builds', 'electron', 'app');

fs.rmSync(dest, { recursive: true, force: true });
fs.mkdirSync(dest, { recursive: true });

const rootFiles = [
    'index.html',
    'faiq_ul_bayan_quran_app.html',
    'manifest.json',
    'offline.html',
    'pwa-register.js',
    'sw.js',
    'version.json',
    'logo.png',
    'favicon.ico',
    'apple-touch-icon.png'
];

for (const entry of fs.readdirSync(root)) {
    if (/^icon-(?:maskable-)?\d+\.png$/i.test(entry)) {
        rootFiles.push(entry);
    }
}

let count = 0;
for (const file of new Set(rootFiles)) {
    const src = path.join(root, file);
    if (fs.existsSync(src)) {
        fs.copyFileSync(src, path.join(dest, file));
        count += 1;
    }
}

function copyDir(srcDir, dstDir) {
    if (!fs.existsSync(srcDir)) return;
    fs.mkdirSync(dstDir, { recursive: true });
    for (const entry of fs.readdirSync(srcDir, { withFileTypes: true })) {
        const srcPath = path.join(srcDir, entry.name);
        const dstPath = path.join(dstDir, entry.name);
        if (entry.isDirectory()) {
            copyDir(srcPath, dstPath);
        } else {
            fs.copyFileSync(srcPath, dstPath);
            count += 1;
        }
    }
}

copyDir(path.join(root, 'data'), path.join(dest, 'data'));
copyDir(path.join(root, 'pages'), path.join(dest, 'pages'));
copyDir(path.join(root, 'vendor'), path.join(dest, 'vendor'));

console.log(`Prepared ${count} offline files for ${target} in ${dest}`);
