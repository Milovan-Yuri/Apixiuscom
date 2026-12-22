#!/usr/bin/env python3
"""Prépare un fichier .zip à envoyer par FTP dans le dossier « www » d'OVH.

  python3 _src/package.py coming-soon   → la page d'attente devient la page d'accueil
  python3 _src/package.py site          → le site complet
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
              'data/.htaccess', 'favicon.ico', 'img/logo-apixius-blanc.png', 'img/apple-touch-icon.png', 'img/favicon-32.png']:
        files[f] = f
elif mode == 'site':
    skip = {'_src', 'dist', '.git', 'README.md', '.gitignore'}
    files = {}
    for p in ROOT.rglob('*'):
        rel = p.relative_to(ROOT)
        if p.is_file() and rel.parts[0] not in skip and rel.as_posix() != 'data/inscrits.csv':
            files[rel.as_posix()] = rel.as_posix()
else:
    sys.exit('Mode inconnu : coming-soon ou site')

with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
    for dest, src in sorted(files.items()):
        z.write(ROOT / src, dest)
print(out, len(files), 'fichiers')
