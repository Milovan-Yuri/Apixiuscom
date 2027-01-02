#!/usr/bin/env python3
"""Prépare un fichier .zip à envoyer par FTP dans le dossier « www » d'OVH.

  python3 _src/package.py coming-soon   → la page d'attente devient la page d'accueil
  python3 _src/package.py site          → le site complet
  python3 _src/package.py complet       → le site complet, mais la page Coming soon reste la page
                                          d'accueil (index.html) ; le site s'ouvre sur accueil.html
                                          et n'est pas référencé par Google (noindex)
Le zip est créé dans le dossier dist/.
"""
import pathlib, sys, zipfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
mode = sys.argv[1] if len(sys.argv) > 1 else 'site'
DIST = ROOT / 'dist'; DIST.mkdir(exist_ok=True)
out = DIST / f'apixius-{mode}.zip'

if mode == 'coming-soon':
    files = {'index.html': 'coming-soon.html'}
    for f in ['css/style.css', 'css/coming-soon.css', 'js/main.js', 'js/coming-soon.js', 'notify.php',
              'data/.htaccess', 'inc/.htaccess', 'favicon.ico', 'img/logo-apixius-blanc.png', 'img/apple-touch-icon.png', 'img/favicon-32.png']:
        files[f] = f
elif mode in ('site', 'complet'):
    skip = {'_src', 'dist', '.git', 'README.md', '.gitignore'}
    files = {}
    for p in ROOT.rglob('*'):
        rel = p.relative_to(ROOT)
        if p.is_file() and p.suffix != '.zip' and rel.parts[0] not in skip and rel.as_posix() != 'data/inscrits.csv':
            files[rel.as_posix()] = rel.as_posix()
else:
    sys.exit('Mode inconnu : coming-soon ou site')

contents = {}
if mode == 'complet':
    files.pop('coming-soon.html', None)
    files.pop('sitemap.xml', None)  # site pas encore ouvert à Google
    files.pop('robots.txt', None)
    files['accueil.html'] = files.pop('index.html')
    for dest, src in files.items():
        if dest.endswith('.html'):
            h = (ROOT / src).read_text(encoding='utf-8')
            if '/' in dest:  # en/ et ar/ : leur accueil reste index.html ; seul le lien vers le français change
                h = h.replace('href="../index.html', 'href="../accueil.html')
            else:
                h = h.replace('href="index.html', 'href="accueil.html').replace('href="en/accueil.html', 'href="en/index.html').replace('href="ar/accueil.html', 'href="ar/index.html')
            h = h.replace('<meta charset="UTF-8">', '<meta charset="UTF-8">\n  <meta name="robots" content="noindex">', 1)
            contents[dest] = h
    files['index.html'] = 'coming-soon.html'

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for dest, src in sorted(files.items()):
        if dest in contents: z.writestr(dest, contents[dest])
        else: z.write(ROOT / src, dest)
print(out, len(files), 'fichiers')
