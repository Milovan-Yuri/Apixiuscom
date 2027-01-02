#!/usr/bin/env python3
"""Génère les pages HTML du site à partir de _src/pages et _src/partials.

Usage : python3 _src/build.py   (depuis n'importe quel dossier)
Chaque page commence par un bloc de réglages :
<!--
title: Titre de l'onglet
description: Description pour Google
active: accueil|solutions|tarifs|services|contact
css: fichier.css (optionnel)
Les pages modules sont générées par _src/gen/modules.py (à lancer avant ce script).
js: fichier.js (optionnel)
-->
"""
import pathlib, re

SRC = pathlib.Path(__file__).resolve().parent
ROOT = SRC.parent
partial = lambda n: (SRC / 'partials' / n).read_text(encoding='utf-8')

for page in sorted((SRC / 'pages').glob('*.html')):
    raw = page.read_text(encoding='utf-8')
    m = re.match(r'\s*<!--(.*?)-->\s*', raw, re.S)
    meta = dict(l.split(':', 1) for l in m.group(1).strip().splitlines() if ':' in l)
    meta = {k.strip(): v.strip() for k, v in meta.items()}
    body = raw[m.end():]
    extra_css = ''.join(f'\n  <link rel="stylesheet" href="css/{c.strip()}">' for c in meta.get('css', '').split(',') if c.strip())
    extra_js = ''.join(f'\n<script src="js/{j.strip()}"></script>' for j in meta.get('js', '').split(',') if j.strip())
    header = partial('header.html').replace('{{page}}', page.name)
    active = meta.get('active', '')
    header = header.replace(f'data-nav="{active}"', f'data-nav="{active}" class="active"') if active else header
    html = (partial('head.html')
            .replace('{{title}}', meta['title'])
            .replace('{{description}}', meta['description'])
            .replace('{{extra_css}}', extra_css)
            .replace('{{canonical}}', 'https://apixius.com/' + ('' if page.name == 'index.html' else page.name))
            + header + body + partial('footer.html').replace('{{extra_js}}', extra_js))
    (ROOT / page.name).write_text(html, encoding='utf-8')
    print('ok', page.name)

# Versions anglaise et arabe (dossiers en/ et ar/)
import subprocess, sys
subprocess.run([sys.executable, str(SRC / 'i18n' / 'translate.py')], check=True)
