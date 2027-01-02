"""Génère _src/pages/logiciel-village-loisirs-camping.html : la page OneSystem.

OneSystem = le nom donné par le propriétaire à l'idée « un seul logiciel pour tout le lieu ».
Arguments tirés de la documentation du logiciel (un seul Z, une licence, même moteur de commande,
note de chambre, fidélité commune, stock central). Les campings ne sont pas décrits dans la doc :
aucune fonction propre (emplacements, bracelets, tourniquets) n'est annoncée.
Usage : python3 _src/gen/onesystem.py && python3 _src/build.py
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from icons import svg, page_hero, CTA
from modules_data import MODULES

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BY = {m['id']: m for m in MODULES}
SLUG = 'logiciel-village-loisirs-camping'

def chips(ids):
    return ''.join(f'<a href="{BY[i]["slug"]}.html">{BY[i]["name"]}{" <em>à venir</em>" if BY[i].get("soon") else ""}</a>' for i in ids)

ARGS = [
 ('caisse', 'c1', 'Une licence, un seul Z', "Tout le lieu a une seule licence, une seule série de tickets et un seul Z par jour, quel que soit le nombre de points de vente. Les chiffres de chacun se lisent dans les rapports."),
 ('commande', 'c2', 'Le même moteur de commande partout', "Caisse, QR code à table, borne, commande en ligne et livraison passent par le même moteur : une seule carte, des prix calculés au même endroit."),
 ('multi', 'c3', 'Chaque point de vente garde sa place', "Chaque restaurant, café ou boutique a sa carte, ses postes et son équipe. Un serveur du café ne prend des commandes qu'au café."),
 ('hotel', 'c5', 'Tout sur la chambre', "Le client de l'hôtel met son repas, sa partie de bowling ou son minibar sur sa chambre, et règle tout au départ."),
 ('fidelite', 'c7', 'Une fidélité commune', "Le client gagne et utilise ses points dans tous les points de vente du lieu : au restaurant, à la boutique comme au bowling."),
 ('stock', 'c6', 'Un stock central', "Une réserve centrale alimente les cuisines, les bars et la supérette, avec des transferts suivis entre les lieux."),
]

PLACES = [
 ('bowl', 'c2', 'Villages et complexes de loisirs', "Restaurants, cafés, bowling, billard, karaoké, boutiques et snack réunis sur un même site.",
  ['caisse', 'bowl', 'pool', 'retail', 'kiosk', 'club']),
 ('hotel', 'c5', 'Campings et villages de vacances', "Le restaurant, le snack de la piscine, l'épicerie, la boutique et les animations du camping dans le même logiciel. Les hébergements en dur (chambres, bungalows, chalets) se gèrent avec ApixStay.",
  ['caisse', 'retail', 'stay', 'kiosk', 'pass', 'club']),
 ('star', 'c7', 'Hôtels-clubs et resorts', "Réception, restaurants, bars, boutique et activités, avec une seule note pour le client.",
  ['stay', 'caisse', 'order', 'book', 'team', 'fin']),
 ('pass', 'c8', 'Beach clubs, piscines et parcs', "L'entrée ou le day pass, le bar, le restaurant et la boutique, avec un montant à consommer sur le billet.",
  ['pass', 'caisse', 'order', 'retail', 'club']),
 ('kiosk', 'c3', 'Food courts et galeries', "Plusieurs comptoirs, des bornes de commande, une carte commune et un écran d'appel.",
  ['kiosk', 'kds', 'caisse', 'club', 'reporting']),
 ('retail', 'c6', 'Stations, golfs et centres de loisirs', "Un café, une boutique, une épicerie et une activité à l'heure sur le même site.",
  ['caisse', 'retail', 'stock', 'bowl', 'book']),
]

EXAMPLE = [('3', 'restaurants'), ('2', 'cafés'), ('10', 'pistes de bowling et 2 karaokés'), ('6', 'tables de billard'),
           ('30', "chambres d'hôtel"), ('3', 'boutiques de souvenirs'), ('1', 'supérette avec vente au poids'), ('3', 'bornes au snack')]

FAQ = [
 ("Qu'est-ce que OneSystem ?", "OneSystem, c'est l'idée au cœur d'Apixius : un seul logiciel pour tous les points de vente d'un même lieu. Restaurants, cafés, boutiques, épicerie, snack, hôtel et activités partagent la même caisse, les mêmes clients, le même stock et un seul Z."),
 ("Peut-on séparer les chiffres de chaque point de vente ?", "Oui. Chaque point de vente a sa carte, ses postes et son équipe, et ses chiffres se lisent à part dans les rapports. Le responsable voit l'ensemble et fait le Z de tout le lieu."),
 ("Apixius convient-il à un camping ?", "Oui pour tous les points de vente du camping : restaurant, snack, bar, épicerie, boutique et animations, ainsi que les hébergements en dur avec ApixStay. La gestion des emplacements de tentes et de caravanes n'est pas prévue pour l'instant."),
 ("Le client de l'hôtel peut-il tout mettre sur sa chambre ?", "Oui. Repas, consommations, partie de bowling ou minibar vont sur le compte de séjour et sont réglés au départ."),
 ("Faut-il prendre tous les modules ?", "Non. Vous partez de la caisse et ajoutez les modules de chaque point de vente selon vos besoins. Certains modules, comme ApixBowl, ApixKiosk et ApixPass, arrivent bientôt."),
]

args = ''.join(f'<div class="mini reveal"><span class="module__icon {c}">{svg(ic)}</span><h3>{t}</h3><p>{d}</p></div>' for ic, c, t, d in ARGS)
places = ''.join(f'<div class="metier reveal"><span class="module__icon {c}">{svg(ic)}</span><h3>{t}</h3><p>{d}</p><div class="metier__mods">{chips(ids)}</div></div>' for ic, c, t, d, ids in PLACES)
example = ''.join(f'<li><strong>{n}</strong><span>{t}</span></li>' for n, t in EXAMPLE)
faq_html = ''.join(f'<details{" open" if k == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for k, (q, a) in enumerate(FAQ))
ld = [{"@context": "https://schema.org", "@type": "FAQPage",
       "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]},
      {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Accueil", "item": "https://apixius.com/"},
        {"@type": "ListItem", "position": 2, "name": "OneSystem", "item": f"https://apixius.com/{SLUG}.html"}]}]

hero = page_hero('OneSystem',
  'Un seul logiciel pour <span class="typed" data-words="tout votre lieu|tous vos points de vente|vos villages de loisirs|vos campings"><span class="typed__text">tout votre lieu</span></span>',
  "Restaurants, cafés, boutique, épicerie, fast-food, hôtel et activités : avec OneSystem, tous les points de vente d'un même site partagent la même caisse, les mêmes clients, le même stock et un seul Z.",
  '<span>OneSystem</span>')

html = f'''<!--
title: OneSystem – un seul logiciel pour villages de loisirs, campings, resorts et complexes | Apixius
description: OneSystem d'Apixius : un seul logiciel de caisse et de gestion pour villages de loisirs, campings, hôtels-clubs, beach clubs et food courts. Restaurant, boutique, épicerie, snack, hôtel et activités avec un seul Z.
active: onesystem
-->
{hero}
<!-- ========== LE PRINCIPE ========== -->
<section class="section">
  <div class="container split">
    <div class="split__text reveal">
      <span class="eyebrow">Le principe</span>
      <h2>Un lieu, plusieurs activités, un seul système</h2>
      <p>Dans un village de loisirs, un camping ou un resort, on trouve souvent un restaurant, un snack, un bar, une épicerie, une boutique, des chambres et des activités. Chacun a souvent son propre logiciel : les clients, les stocks et les chiffres sont éparpillés, et le soir il faut tout recompter.</p>
      <p>Avec <strong>OneSystem</strong>, tous ces points de vente fonctionnent dans Apixius. Chaque dirham est compté une seule fois, d'un module à l'autre, et vous voyez l'activité de tout le lieu sur un même écran.</p>
    </div>
    <div class="onesys reveal" aria-hidden="true">
      <div class="onesys__core"><strong>OneSystem</strong><span>1 caisse · 1 Z · 1 fidélité</span></div>
      {''.join(f'<span class="onesys__node n{k}"><i class="module__icon module__icon--sm {BY[i]["c"]}">{svg(BY[i]["ic"])}</i>{lab}</span>' for k, (i, lab) in enumerate([('caisse', 'Restaurant'), ('kiosk', 'Fast-food'), ('retail', 'Boutique'), ('stock', 'Épicerie'), ('stay', 'Hôtel'), ('bowl', 'Jeux')]))}
    </div>
  </div>
</section>

<!-- ========== AVANTAGES ========== -->
<section class="section section--soft">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Pourquoi OneSystem</span>
      <h2>Tout le lieu, piloté d'un seul endroit</h2>
    </div>
    <div class="mini-grid mini-grid--3">{args}</div>
  </div>
</section>

<!-- ========== LIEUX ========== -->
<section class="section section--metiers">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Pour quels lieux ?</span>
      <h2>Partout où plusieurs activités se côtoient</h2>
      <p>Quelques exemples de lieux où OneSystem simplifie la gestion, avec les modules utiles à chacun.</p>
    </div>
    <div class="metiers metiers--3">{places}</div>
  </div>
</section>

<!-- ========== EXEMPLE ========== -->
<section class="section section--soft">
  <div class="container split">
    <div class="split__text reveal">
      <span class="eyebrow">Exemple</span>
      <h2>Un complexe de loisirs complet, dans un seul logiciel</h2>
      <p>Nous avons simulé plusieurs jours de service d'un grand complexe de loisirs, avec tous les modules : 13 points de vente, 17 postes et 38 personnes, pour un seul Z par jour.</p>
      <p>Une famille joue au bowling à 18 h et dîne à 20 h : les deux réservations sont dans le même cahier. Le client de l'hôtel met tout sur sa chambre. Le responsable voit tous les points de vente et clôture la journée en une fois.</p>
    </div>
    <ul class="onesys-example reveal">{example}</ul>
  </div>
</section>

<!-- ========== FAQ ========== -->
<section class="section">
  <div class="container faq-wrap">
    <div class="section__head section__head--left reveal">
      <span class="eyebrow">Questions fréquentes</span>
      <h2>Vos questions sur OneSystem</h2>
      <p>Vous gérez un lieu avec plusieurs activités ? Parlons de votre projet.</p>
      <a href="inscription.html?type=devis" class="btn btn--primary">Demander un devis</a>
    </div>
    <div class="faq reveal">{faq_html}</div>
  </div>
</section>
{CTA}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
'''
open(os.path.join(ROOT, '_src/pages', SLUG + '.html'), 'w').write(html)
print('ok', SLUG)
