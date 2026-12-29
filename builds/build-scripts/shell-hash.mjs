import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';

const mode = process.argv[2] || 'hash';
const root = process.cwd();
const androidDir = path.join(root, 'builds', 'android');
const hashFile = path.join(root, 'builds', 'android-shell.sha256');

function walk(dir, list) {
    if (!fs.existsSync(dir)) return;
    for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
        if (entry.name === 'build' || entry.name === '.gradle') continue;
        const full = path.join(dir, entry.name);
        const rel = path.relative(root, full).replace(/\\/g, '/');
        if (rel.startsWith('builds/android/app/src/bundled/assets')) continue;
        if (entry.isDirectory()) {
            walk(full, list);
        } else {
            list.push({ full, rel });
        }
    }
}

const files = [];
walk(androidDir, files);
files.sort((a, b) => a.rel.localeCompare(b.rel));

const hash = crypto.createHash('sha256');
for (const file of files) {
    hash.update(file.rel);
    hash.update('\0');
    hash.update(fs.readFileSync(file.full));
    hash.update('\0');
}
const digest = hash.digest('hex');

if (mode === 'write') {
    fs.writeFileSync(hashFile, `${digest}\n`, 'utf8');
    console.log(`Wrote android-shell.sha256: ${digest}`);
} else {
    const previous = fs.existsSync(hashFile) ? fs.readFileSync(hashFile, 'utf8').trim() : '';
    const changed = previous !== digest;
    const outputFile = process.env.GITHUB_OUTPUT;
    if (outputFile) {
        fs.appendFileSync(outputFile, `hash=${digest}\nshell_changed=${changed}\n`);
    }
    console.log(`shell_hash=${digest} shell_changed=${changed}`);
}
