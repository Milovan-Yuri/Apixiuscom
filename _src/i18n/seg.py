"""Découpage commun des pages en phrases à traduire (utilisé par extract.py et translate.py)."""
import json, re
from bs4 import BeautifulSoup, NavigableString, Tag, Comment

INLINE = {'a', 'strong', 'em', 'b', 'i', 'span', 'small', 'br', 'sup', 'sub', 'abbr', 'mark', 'u'}
SKIP = {'script', 'style', 'svg', 'noscript', 'head'}
ATTRS = ('alt', 'aria-label', 'placeholder', 'title', 'data-words')
HAS_LETTER = re.compile(r'[A-Za-zÀ-ÿ]')

def norm(s):
    return re.sub(r'\s+', ' ', s).strip()

def is_leaf(el):
    """Élément dont tout le contenu est du texte et des balises « en ligne » (sans svg ni image)."""
    for d in el.descendants:
        if isinstance(d, Tag) and (d.name not in INLINE or d.find(['svg', 'img'])):
            return False
    return True

def walk(soup, on_html, on_text, on_attr):
    """on_html(el, key) pour un bloc, on_text(node, key) pour un texte isolé, on_attr(el, attr, key)."""
    def visit(el):
        for a in ATTRS:
            if el.has_attr(a) and HAS_LETTER.search(el[a]) and not (a == 'data-words' and leafdone(el)):
                on_attr(el, a, norm(el[a]))
        if el.name in SKIP or el.get('translate') == 'no':
            return
        if el.name not in ('html', 'body') and is_leaf(el):
            inner = norm(el.decode_contents())
            if HAS_LETTER.search(el.get_text()):
                on_html(el, inner)
            for d in el.find_all(True):  # attributs à l'intérieur d'un bloc : déjà dans le bloc
                pass
            return
        for c in list(el.children):
            if isinstance(c, Comment):
                continue
            if isinstance(c, NavigableString):
                if HAS_LETTER.search(c):
                    on_text(c, norm(str(c)))
            elif isinstance(c, Tag):
                visit(c)
    def leafdone(el):
        p = el.parent
        while p is not None and isinstance(p, Tag):
            if p.name not in ('html', 'body', '[document]') and is_leaf(p): return True
            p = p.parent
        return False
    visit(soup)

def page_meta(soup):
    """Titre, description et données structurées."""
    out = []
    t = soup.find('title')
    if t: out.append(norm(t.get_text()))
    for m in soup.find_all('meta'):
        if m.get('name') == 'description' or m.get('property') in ('og:title', 'og:description'):
            out.append(norm(m['content']))
    for s in soup.find_all('script', type='application/ld+json'):
        for v in ld_strings(json.loads(s.string)):
            out.append(v)
    return out

LD_KEYS = {'name', 'text', 'description', 'applicationCategory', 'alternateName'}
def ld_strings(o, key=None):
    if isinstance(o, dict):
        for k, v in o.items(): yield from ld_strings(v, k)
    elif isinstance(o, list):
        for v in o: yield from ld_strings(v, key)
    elif isinstance(o, str) and key in LD_KEYS and HAS_LETTER.search(o):
        yield norm(o)

def ld_translate(o, tr, key=None):
    if isinstance(o, dict): return {k: ld_translate(v, tr, k) for k, v in o.items()}
    if isinstance(o, list): return [ld_translate(v, tr, key) for v in o]
    if isinstance(o, str) and key in LD_KEYS and HAS_LETTER.search(o): return tr(norm(o))
    return o

# Les noms de modules et les nombres deviennent des repères {0}, {1}… : une phrase modèle
# (« Vos questions sur {0} ») se traduit une seule fois pour tous les modules.
TOKEN = re.compile(r'Apix(?!ius)[A-Z]\w*(?: Pro)?|(?<![\w.#/=-])\d[\d\u202f\u00a0 ]*\d(?![\w-])|(?<![\w.#/=-])\d(?![\w-])')
def templ(key):
    vals = []
    def rep(m):
        vals.append(m.group(0)); return '{%d}' % (len(vals) - 1)
    return TOKEN.sub(rep, key), vals

def fill(t, vals):
    return re.sub(r'\{(\d+)\}', lambda m: vals[int(m.group(1))], t)

IDENTITY = re.compile(r'^[\s{}0-9·|/+–—:.,()&→-]*(?:(?:Apixius|OneSystem|html|BusinessApplication|contact@apixius\.com|DH|HT|QR|Z|OK|KDS|PDF|CSV|POS|ERP|SaaS|[{}0-9]+)[\s·|/+–—:.,()&→-]*)*$')
