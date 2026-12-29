import os, json, time, subprocess
from concurrent.futures import ThreadPoolExecutor, as_completed

UA = 'Mozilla/5.0 (compatible; Google-Agent; +https://developers.google.com/crawling/docs/crawlers-fetchers/google-agent)'
DATA_DIR = 'work/faiq_ul_bayan/corpus'
os.makedirs(os.path.join(DATA_DIR, 'editions'), exist_ok=True)

def fetch_curl(url, path):
    # Verify existing file is valid JSON (or non-empty txt)
    if os.path.exists(path) and os.path.getsize(path) > 500:
        if path.endswith('.json'):
            try:
                with open(path, 'rb') as f:
                    json.load(f)
                return (path, 'cached', os.path.getsize(path))
            except Exception:
                os.remove(path)
        else:
            return (path, 'cached', os.path.getsize(path))
    tmp = path + '.part'
    cmd = ['curl', '-fsSL', '--compressed', '--retry', '5', '--retry-delay', '1',
           '-A', UA, '-o', tmp, url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode == 0 and os.path.exists(tmp) and os.path.getsize(tmp) > 500:
        if path.endswith('.json'):
            try:
                with open(tmp, 'rb') as f:
                    json.load(f)
            except Exception as e:
                os.remove(tmp)
                return (path, f'BAD_JSON: {e}', 0)
        os.replace(tmp, path)
        return (path, 'ok', os.path.getsize(path))
    if os.path.exists(tmp):
        os.remove(tmp)
    return (path, f'ERR rc={r.returncode}: {r.stderr.strip()[:100]}', 0)

with open('work/faiq_ul_bayan/fawaz_editions.json') as f:
    fawaz = json.load(f)

FAWAZ_EDITIONS = [
    'ara_quranindopak', 'ara_quransimple',
    'ara_kingfahadquranc', 'ara_jalaladdinalmah',
    'ara_quran_la', 'ara_quran_la1', 'ara_quran_la2',
    'urd_fatehmuhammadja', 'urd_muhammadtaqiusm', 'urd_mahmoodulhassan',
    'urd_abulaalamaududi_la', 'urd_muhammadjunagar_la',
    'eng_muhammadtaqiusm', 'eng_abdelhaleem', 'eng_abdullahyusufal', 'eng_muhammadtaqiudd',
    'pus_abdulwalikhan', 'pus_zakariaabulsala',
    'pan_drmuhamadhabibb', 'pan_drmuhamadhabibb_la',
    'snd_tajmehmoodamrot',
    'ben_muhiuddinkhan', 'ben_muhiuddinkhan_la', 'ben_abubakrzakaria',
    'hin_suhelfarooqkhan', 'hin_suhelfarooqkhan_la',
    'guj_rabilaalomari', 'guj_rabilaalomari_la',
    'mal_abdulhameedmada', 'tam_abdulhameedbaqa', 'tel_abdulraheemmoha',
    'kan_abdussalamputhi', 'mar_muhammadshafiia', 'asm_shaykhrafeequli',
    'fas_abdolmohammaday', 'tur_diyanetisleri',
    'ind_kingfahdcomplex', 'msa_abdullahmuhamma',
    'fra_muhammadhamidul', 'spa_muhammadisagarc', 'deu_aburidamuhammad',
    'rus_elmirkuliev', 'zho_majian', 'jpn_ryoichimita', 'kor_hamidchoi',
    'por_samirelhayek', 'ita_hamzarobertopic', 'swa_alimuhsinalbarw',
    'uzb_muhammadsodikmu', 'bos_besimkorkut', 'kur_burhanmuhammada',
    'som_mahmudmuhammada', 'hau_abubakarmahmoud', 'nld_salomokeyzer',
    'tha_kingfahadquranc', 'vie_rowwadtranslati', 'sqi_hasanefendinahi',
    'aze_vasimmammadaliy', 'kaz_khalifahaltai', 'tgk_abdolmohammaday',
    'uig_muhammadsaleh'
]

tasks = []
for key in FAWAZ_EDITIONS:
    if key in fawaz:
        tasks.append((fawaz[key]['linkmin'], os.path.join(DATA_DIR, 'editions', f'fawaz_{key}.json')))

ALQURAN_EDITIONS = [
    ('en.sahih', 'https://api.alquran.cloud/v1/quran/en.sahih'),
    ('en.transliteration', 'https://api.alquran.cloud/v1/quran/en.transliteration'),
    ('tr.transliteration', 'https://api.alquran.cloud/v1/quran/tr.transliteration'),
    ('ru.transliteration', 'https://api.alquran.cloud/v1/quran/ru.transliteration'),
    ('quran-uthmani', 'https://api.alquran.cloud/v1/quran/quran-uthmani'),
    ('meta', 'https://api.alquran.cloud/v1/meta'),
]
for name, url in ALQURAN_EDITIONS:
    tasks.append((url, os.path.join(DATA_DIR, 'editions', f'alquran_{name}.json')))

tasks.append(('https://raw.githubusercontent.com/mustafa0x/quran-morphology/master/quran-morphology.txt',
              os.path.join(DATA_DIR, 'quran-morphology.txt')))
tasks.append(('https://raw.githubusercontent.com/mustafa0x/quran-morphology/master/morphology-terms-ar.json',
              os.path.join(DATA_DIR, 'morphology-terms-ar.json')))
tasks.append(('https://api.quran.com/api/v4/chapters?language=en',
              os.path.join(DATA_DIR, 'chapters_en.json')))
tasks.append(('https://api.quran.com/api/v4/chapters?language=ur',
              os.path.join(DATA_DIR, 'chapters_ur.json')))

t0 = time.time()
ok = 0
errs = []
with ThreadPoolExecutor(max_workers=8) as ex:
    futs = [ex.submit(fetch_curl, u, p) for u, p in tasks]
    for fut in as_completed(futs):
        p, st, sz = fut.result()
        if st in ('ok', 'cached'):
            ok += 1
        else:
            errs.append((p, st))

print(f"CURL CORPUS P1 DONE: {ok}/{len(tasks)} files in {time.time()-t0:.1f}s, errors={len(errs)}")
for e in errs:
    print("  ERR:", e)
