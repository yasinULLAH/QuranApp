import os, json, time, subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = 'Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)'
WBW_DIR = 'work/faiq_ul_bayan/corpus/wbw'
os.makedirs(WBW_DIR, exist_ok=True)

# Base language 'ur' fetches full word scripts (uthmani, indopak, imlaei) + transliteration + ayah meta + Urdu WBW
# Secondary languages fetch only word translation text per chapter
LANGS = ['ur', 'en', 'bn', 'hi', 'id', 'tr', 'ta', 'fa', 'inh']

def curl_json(url):
    cmd = ['curl', '-fsSL', '--compressed', '--retry', '5', '--retry-delay', '1', '-A', UA, url]
    r = subprocess.run(cmd, capture_output=True)
    if r.returncode != 0:
        raise RuntimeError(f"curl rc={r.returncode} for {url}")
    return json.loads(r.stdout)

def fetch_chapter_lang(ch, lang):
    out_path = os.path.join(WBW_DIR, f'{lang}_ch{ch:03d}.json')
    if os.path.exists(out_path) and os.path.getsize(out_path) > 100:
        try:
            with open(out_path, 'rb') as f:
                json.load(f)
            return (lang, ch, 'cached')
        except Exception:
            os.remove(out_path)
    all_verses = []
    page = 1
    while True:
        if lang == 'ur':
            url = (f"https://api.quran.com/api/v4/verses/by_chapter/{ch}"
                   f"?language=ur&words=true"
                   f"&word_fields=text_uthmani,text_indopak,text_imlaei,location"
                   f"&per_page=50&page={page}")
        else:
            url = (f"https://api.quran.com/api/v4/verses/by_chapter/{ch}"
                   f"?language={lang}&words=true"
                   f"&word_fields=location"
                   f"&per_page=50&page={page}")
        data = curl_json(url)
        verses = data.get('verses', [])
        if lang == 'ur':
            all_verses.extend(verses)
        else:
            # Store compactly: {verse_key: [(location, translation_text), ...]}
            for v in verses:
                ws = []
                for w in v.get('words', []):
                    if w.get('char_type_name') == 'word':
                        ws.append([w.get('location'), w.get('translation', {}).get('text', '')])
                all_verses.append({'verse_key': v['verse_key'], 'words': ws})
        pag = data.get('pagination', {})
        if not pag.get('next_page'):
            break
        page = pag['next_page']
    tmp = out_path + '.part'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(all_verses, f, ensure_ascii=False)
    os.replace(tmp, out_path)
    return (lang, ch, 'ok')

if __name__ == '__main__':
    t0 = time.time()
    tasks = [(ch, lang) for lang in LANGS for ch in range(1, 115)]
    ok = 0
    errs = []
    with ThreadPoolExecutor(max_workers=12) as ex:
        futs = {ex.submit(fetch_chapter_lang, ch, lang): (ch, lang) for ch, lang in tasks}
        for fut in as_completed(futs):
            ch, lang = futs[fut]
            try:
                fut.result()
                ok += 1
                if ok % 150 == 0:
                    print(f"  WBW progress: {ok}/{len(tasks)} ({time.time()-t0:.1f}s)", flush=True)
            except Exception as e:
                errs.append((lang, ch, str(e)))
    print(f"WBW COMPLETE: {ok}/{len(tasks)} in {time.time()-t0:.1f}s, errors={len(errs)}")
    for e in errs[:10]:
        print("  ERR:", e)
