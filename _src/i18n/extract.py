"""Liste les phrases françaises du site qui n'ont pas encore de traduction.
Usage : python3 _src/i18n/extract.py   → écrit _src/i18n/todo-en.json et todo-ar.json
"""
import json, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from seg import walk, page_meta, templ, IDENTITY
from bs4 import BeautifulSoup

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).parent
PAGES = sorted(p for p in ROOT.glob('*.html') if p.name != 'coming-soon.html')

def segments():
    seen = {}
    for p in PAGES:
        soup = BeautifulSoup(p.read_text(encoding='utf-8'), 'html.parser')
        keys = page_meta(soup)
        walk(soup, lambda el, k: keys.append(k), lambda n, k: keys.append(k), lambda el, a, k: keys.append(k))
        for k in keys: seen.setdefault(k, p.name)
    return seen

def todo(lang):
    f = HERE / f'{lang}.json'
    done = json.loads(f.read_text(encoding='utf-8')) if f.exists() else {}
    out = {}
    for k in segments():
        tk, _ = templ(k)
        if tk not in done and not IDENTITY.match(tk): out.setdefault(tk, None)
    return list(out)

if __name__ == '__main__':
    W = HERE / 'work'; W.mkdir(exist_ok=True)
    for old in W.glob('fr-*.txt'): old.unlink()
    t = todo('en')
    size = 180
    for n in range(0, len(t), size):
        (W / f'fr-{n // size:02d}.txt').write_text(''.join(f'{i}\t{k}\n' for i, k in enumerate(t[n:n + size], n)), encoding='utf-8')
    (W / 'keys.json').write_text(json.dumps(t, ensure_ascii=False), encoding='utf-8')
    print(len(t), 'phrases à traduire en', -(-len(t) // size), 'lots dans _src/i18n/work/')
