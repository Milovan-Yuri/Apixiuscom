"""Génère une page par module dans _src/pages/ à partir de modules_data.py.

Usage : python3 _src/gen/modules.py && python3 _src/build.py
"""
import json, os, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from icons import I, svg, page_hero, CTA
from modules_data import MODULES, COMMUN_FAQ

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
I.update({
 'reglages': '<path d="M4 6h10M18 6h2M4 12h4M12 12h8M4 18h12M20 18h0"/><circle cx="16" cy="6" r="2"/><circle cx="10" cy="12" r="2"/><circle cx="18" cy="18" r="2"/>',
 'materiel': '<path d="M6 9V3h12v6"/><rect x="3" y="9" width="18" height="8" rx="2"/><path d="M6 14h12v7H6z"/>',
 'kds': '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4M12 7c-1.5 1.5-2 2.6-2 3.6a2 2 0 0 0 4 0c0-1-.5-2.1-2-3.6Z"/>',
 'go': '<path d="M5 17a2 2 0 1 0 0 .01M19 17a2 2 0 1 0 0 .01M7 17h8l2-6h-5l-2 3H5M14 7h3l2 4"/>',
 'retail': '<path d="M6 7h12l1 14H5L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0M9 12v4M12 12v4M15 12v4"/>',
 'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v7h-4M17 21v-2"/>',
 'fin': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4M16 3v3M8 3v3"/>',
 'stockpro': '<path d="M21 8 12 3 3 8v8l9 5 9-5V8Z"/><path d="m3 8 9 5 9-5M12 13v8M16.5 5.5l-9 5"/>',
})
BY = {m['id']: m for m in MODULES}
CHECK = svg('check')
esc = lambda s: html.escape(s, quote=True)

def faq_items(m):
    soon = (f"Quand {m['name']} sera-t-il disponible ?",
            f"{m['name']} est en cours de finalisation et n'est pas encore ouvert à la vente. Laissez vos coordonnées : vous serez prévenu dès son lancement, avec son tarif.")
    out = []
    for q in m['faq']:
        if q == 'essai' and m.get('soon'): out.append(soon)
        else: out.append(COMMUN_FAQ[q] if isinstance(q, str) else q)
    if m.get('soon') and soon not in out: out.append(soon)
    return out

def shots(m):
    if not m['shots']:
        return ''
    figs = ''.join(f'''
      <figure class="reveal">
        <div class="shot"><div class="shot__bar"><i></i><i></i><i></i><span>{m['name']}</span></div><img src="img/apercus/{f}.webp" alt="{esc(alt)} – {m['name']} (données de démonstration)" loading="lazy" width="1200"></div>
        <figcaption>{alt}</figcaption>
      </figure>''' for f, alt in m['shots'])
    cls = 'mod-shots' + (' mod-shots--multi' if len(m['shots']) > 1 else '')
    return f'''
<!-- ========== APERÇUS ========== -->
<section class="section section--soft">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Aperçu</span>
      <h2>{m['name']} en images</h2>
    </div>
    <div class="{cls}">{figs}
    </div>
    <p class="shots-note">Captures réelles du logiciel, avec des données de démonstration.</p>
  </div>
</section>
'''

def page(m):
    faqs = faq_items(m)
    groups = ''.join(f'''
      <div class="fgroup reveal">
        <h3><span class="module__icon module__icon--sm {m['c']}">{svg(m['ic'])}</span>{g}</h3>
        <ul class="feature__list">{''.join(f'<li><span>{CHECK}</span>{x}</li>' for x in items)}</ul>
      </div>''' for g, items in m['groups'])
    who = ''.join(f'<div class="mini reveal"><h3>{t}</h3><p>{d}</p></div>' for t, d in m['who'])
    links = ''.join(f'''
      <a href="{BY[i]['slug']}.html" class="module reveal">
        <span class="module__icon {BY[i]['c']}">{svg(BY[i]['ic'])}</span>
        <h3>{BY[i]['name']}</h3>
        <p>{BY[i]['badge']}{' · <em class="soon-tag">à venir</em>' if BY[i].get('soon') else ''}</p>
        <span class="module__link">Découvrir <span>→</span></span>
      </a>''' for i in m['links'])
    faq_html = ''.join(f'<details{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(faqs))
    price_main, price_sub = m['price']
    ld = [
      {"@context": "https://schema.org", "@type": "SoftwareApplication", "name": f"Apixius {m['name']}",
       "applicationCategory": "BusinessApplication", "operatingSystem": "Web, Windows, Android, iOS",
       "description": m['desc'], "url": f"https://apixius.com/{m['slug']}.html",
       "publisher": {"@type": "Organization", "name": "Apixius", "url": "https://apixius.com/"}},
      {"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://apixius.com/"},
        {"@type": "ListItem", "position": 2, "name": "Solutions", "item": "https://apixius.com/solutions.html"},
        {"@type": "ListItem", "position": 3, "name": m['name'], "item": f"https://apixius.com/{m['slug']}.html"}]},
    ]
    hero = page_hero(('À venir · ' if m.get('soon') else '') + m['badge'], m['h1'], m['lead'],
                     f'<a href="solutions.html">Solutions</a><span>/</span><span>{m["name"]}</span>')
    intro = ''.join(f'<p>{p}</p>' for p in m['intro'])
    if m.get('soon'):
        aside = f'''<aside class="mod-price mod-price--soon reveal">
      <span class="eyebrow">Bientôt disponible</span>
      <strong>Lancement à venir</strong>
      <small>{m['name']} n'est pas encore ouvert à la vente. Laissez vos coordonnées pour être prévenu en premier.</small>
      <ul><li>Prévenu dès le lancement</li><li>Tarif communiqué au lancement</li><li>Sans engagement</li></ul>
      <a href="inscription.html?type=acces&amp;module={m['name']}" class="btn btn--primary btn--block">Être prévenu du lancement</a>
      <a href="solutions.html" class="mod-price__link">Voir les modules disponibles →</a>
    </aside>'''
    else:
        aside = f'''<aside class="mod-price reveal">
      <span class="eyebrow">Tarif</span>
      <strong>{price_main}</strong>
      <small>{price_sub}</small>
      <ul><li>Essai gratuit 14 jours</li><li>Sans carte bancaire</li><li>Mise en service accompagnée</li></ul>
      <a href="inscription.html?type=acces" class="btn btn--primary btn--block">Demander un accès</a>
      <a href="tarifs.html" class="mod-price__link">Voir tous les tarifs →</a>
    </aside>'''
    return f'''<!--
title: {m['title']}
description: {m['desc']}
active: solutions
-->
{hero}
<!-- ========== INTRODUCTION ========== -->
<section class="section mod-intro">
  <div class="container mod-intro__inner">
    <div class="reveal">
      <span class="module__icon {m['c']}">{svg(m['ic'])}</span>
      <span class="eyebrow">{m['name']} · {m['badge']}</span>
      <h2>Pourquoi choisir {m['name']} ?</h2>
      {intro}
    </div>
    {aside}
  </div>
</section>
{shots(m)}
<!-- ========== FONCTIONNALITÉS ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Fonctionnalités</span>
      <h2>{'Ce que fera ' if m.get('soon') else 'Tout ce que fait '}{m['name']}</h2>
    </div>
    <div class="fgroups">{groups}
    </div>
  </div>
</section>

<!-- ========== RÉGLAGES ET MATÉRIEL ========== -->
<section class="section section--soft">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Réglages et matériel</span>
      <h2>{m['name']} s'adapte à votre établissement</h2>
    </div>
    <div class="mod-specs">
      <div class="fgroup reveal">
        <h3><span class="module__icon module__icon--sm c3">{svg('reglages')}</span>Ce que vous réglez</h3>
        <ul class="feature__list">{''.join(f'<li><span>{CHECK}</span>{x}</li>' for x in m['settings'])}</ul>
      </div>
      <div class="fgroup reveal">
        <h3><span class="module__icon module__icon--sm c4">{svg('materiel')}</span>Matériel</h3>
        <ul class="feature__list">{''.join(f'<li><span>{CHECK}</span>{x}</li>' for x in m['hardware'])}</ul>
      </div>
    </div>
  </div>
</section>

<!-- ========== POUR QUI ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Pour qui ?</span>
      <h2>{m['name']} est fait pour vous si vous gérez…</h2>
    </div>
    <div class="mini-grid mini-grid--3">{who}</div>
  </div>
</section>

<!-- ========== FAQ ========== -->
<section class="section section--soft">
  <div class="container faq-wrap">
    <div class="section__head reveal">
      <span class="eyebrow">Questions fréquentes</span>
      <h2>Vos questions sur {m['name']}</h2>
    </div>
    <div class="faq reveal">{faq_html}</div>
  </div>
</section>

<!-- ========== MODULES LIÉS ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Tout est connecté</span>
      <h2>À associer avec {m['name']}</h2>
      <p>Les modules d'Apixius partagent les mêmes données : ajoutez-les quand vous en avez besoin.</p>
    </div>
    <div class="modules modules--4">{links}
    </div>
    <div class="modules__more reveal"><a href="solutions.html" class="btn btn--ghost-dark">Voir tous les modules</a></div>
  </div>
</section>
{CTA}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''

for m in MODULES:
    open(os.path.join(ROOT, '_src/pages', m['slug'] + '.html'), 'w').write(page(m))
    print('ok', m['slug'])

# plan du site
pages = ['', 'solutions.html', 'logiciel-village-loisirs-camping.html', 'tarifs.html', 'services.html', 'contact.html', 'inscription.html'] + [m['slug'] + '.html' for m in MODULES]
xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
      ''.join(f'  <url><loc>https://apixius.com/{p}</loc></url>\n' for p in pages) + '</urlset>\n'
open(os.path.join(ROOT, 'sitemap.xml'), 'w').write(xml)
print('ok sitemap.xml')
