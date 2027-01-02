"""Crée les versions anglaise (en/) et arabe (ar/) de chaque page à partir des pages françaises
déjà construites, avec les dictionnaires en.json et ar.json.
Lancé automatiquement par _src/build.py. Les phrases sans traduction restent en français et sont
listées : lancer alors python3 _src/i18n/extract.py, traduire les lots, puis merge.py.
"""
import json, pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from seg import walk, templ, fill, norm, IDENTITY, ld_translate
from bs4 import BeautifulSoup, NavigableString

ROOT = pathlib.Path(__file__).resolve().parents[2]
HERE = pathlib.Path(__file__).parent
SITE = 'https://apixius.com/'
LANGS = {'en': ('en', 'ltr', 'en_US'), 'ar': ('ar', 'rtl', 'ar_MA')}
PAGES = sorted(p for p in ROOT.glob('*.html') if p.name != 'coming-soon.html')
ASSET = re.compile(r'((?:href|src|action)=")(?!https?:|mailto:|#|\.\./|data:)((?:css|js|img)/[^"]*|favicon\.ico|[\w-]+\.php)"')

def url(lang, name):
    return SITE + (f'{lang}/' if lang != 'fr' else '') + ('' if name == 'index.html' else name)

def alternates(name):
    return ''.join(f'\n  <link rel="alternate" hreflang="{l}" href="{url(l, name)}">' for l in ('fr', 'en', 'ar')) + \
           f'\n  <link rel="alternate" hreflang="x-default" href="{url("fr", name)}">'

missing = {}
for lang, (code, direction, locale) in LANGS.items():
    D = json.loads((HERE / f'{lang}.json').read_text(encoding='utf-8'))
    def tr(k, page=''):
        tk, vals = templ(k)
        if IDENTITY.match(tk): return k
        t = D.get(tk)
        if t is None:
            missing.setdefault(lang, {}).setdefault(k, page); return k
        return fill(t, vals)
    out_dir = ROOT / lang; out_dir.mkdir(exist_ok=True)
    for p in PAGES:
        soup = BeautifulSoup(p.read_text(encoding='utf-8'), 'html.parser')
        def on_html(el, k):
            new = tr(k, p.name)
            if new != k:
                el.clear()
                for n in list(BeautifulSoup(new, 'html.parser').contents): el.append(n)
        def on_text(node, k):
            s = str(node); new = tr(k, p.name)
            if new != k:
                node.replace_with(NavigableString(s[:len(s) - len(s.lstrip())] + new + s[len(s.rstrip()):]))
        def on_attr(el, a, k):
            el[a] = tr(k, p.name)
        walk(soup, on_html, on_text, on_attr)
        t = soup.find('title'); t.string = tr(norm(t.get_text()), p.name)
        for m in soup.find_all('meta'):
            if m.get('name') == 'description' or m.get('property') in ('og:title', 'og:description'):
                m['content'] = tr(norm(m['content']), p.name)
            if m.get('property') == 'og:locale': m['content'] = locale
            if m.get('property') == 'og:url': m['content'] = url(lang, p.name)
        for s in soup.find_all('script', type='application/ld+json'):
            s.string = json.dumps(ld_translate(json.loads(s.string), lambda k: tr(k, p.name)), ensure_ascii=False)
        soup.html['lang'] = code
        if direction == 'rtl': soup.html['dir'] = 'rtl'
        soup.find('link', rel='canonical')['href'] = url(lang, p.name)
        # sélecteur de langue
        for box in soup.select('.lang'):
            for a in box.find_all('a'):
                l = a['hreflang']
                a['href'] = p.name if l == lang else ('../' + p.name if l == 'fr' else f'../{l}/{p.name}')
                if l == lang: a['class'] = 'is-active'
                elif a.has_attr('class'): del a['class']
        html = str(soup)
        if direction == 'rtl':  # « 18 450 » ne doit pas s'inverser en arabe
            html = re.sub(r'(?<=\d) (?=\d{3}(?!\d))', '\u202f', html)
        html = ASSET.sub(r'\1../\2"', html)
        html = html.replace('<link rel="canonical"', alternates(p.name).lstrip('\n').lstrip() + '\n  <link rel="canonical"', 1)
        if direction == 'rtl':
            html = html.replace('<link rel="stylesheet" href="../css/style.css">',
                '<link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800&display=swap" rel="stylesheet">\n  <link rel="stylesheet" href="../css/style.css">', 1)
        (out_dir / p.name).write_text(html, encoding='utf-8')
    print('ok', lang, len(PAGES), 'pages')

# liens hreflang dans les pages françaises
for p in PAGES:
    h = p.read_text(encoding='utf-8')
    if 'hreflang="x-default"' not in h:
        h = h.replace('<link rel="canonical"', alternates(p.name).lstrip() + '\n  <link rel="canonical"', 1)
        p.write_text(h, encoding='utf-8')

# plan du site : ajoute les versions en/ et ar/
sm = ROOT / 'sitemap.xml'
if sm.exists():
    x = sm.read_text(encoding='utf-8')
    locs = [l for l in re.findall(r'<loc>(https://apixius\.com/[^<]*)</loc>', x) if '/en/' not in l and '/ar/' not in l]
    extra = ''.join(f'  <url><loc>{l.replace(SITE, SITE + lg + "/", 1)}</loc></url>\n' for lg in ('en', 'ar') for l in locs)
    x = re.sub(r'  <url><loc>https://apixius\.com/(?:en|ar)/[^<]*</loc></url>\n', '', x)
    sm.write_text(x.replace('</urlset>', extra + '</urlset>'), encoding='utf-8')

for lang, m in missing.items():
    print(f'! {lang} : {len(m)} phrases sans traduction (restées en français)')
    for k, pg in list(m.items())[:15]: print('   ', pg, '|', k[:110])
