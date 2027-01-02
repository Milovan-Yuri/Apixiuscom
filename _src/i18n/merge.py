"""Ajoute les traductions de _src/i18n/work/{en,ar}-NN.txt (lignes « numéro<TAB>traduction »)
dans en.json / ar.json, après contrôle des repères {0} et des balises."""
import json, pathlib, re, sys
HERE = pathlib.Path(__file__).parent; W = HERE / 'work'
keys = json.loads((W / 'keys.json').read_text(encoding='utf-8'))
sig = lambda s: (sorted(re.findall(r'\{\d+\}', s)), sorted(re.findall(r'<(/?[a-z]+)', s)), sorted(re.findall(r'href="[^"]*"', s)))
bad = 0
for lang in ('en', 'ar'):
    f = HERE / f'{lang}.json'
    d = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
    n = 0
    for part in sorted(W.glob(f'{lang}-*.txt')):
        for line in part.read_text(encoding='utf-8').splitlines():
            if not line.strip(): continue
            i, t = line.split('\t', 1)
            k = keys[int(i)]
            if sig(k) != sig(t):
                bad += 1; print(f'! {lang} {i}: {k}\n   → {t}'); continue
            d[k] = t.strip(); n += 1
    f.write_text(json.dumps(d, ensure_ascii=False, indent=0, sort_keys=True), encoding='utf-8')
    print(lang, n, 'ajoutées,', len(d), 'au total')
sys.exit(1 if bad else 0)
