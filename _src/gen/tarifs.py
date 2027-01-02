"""Génère _src/pages/tarifs.html.

Tous les prix sont ici (DH HT par mois et par établissement). Source : étude de tarification du
29/12/2026 de la session POS : seule la base à 249 DH est décidée, le reste est provisoire.
Après modification : python3 _src/gen/tarifs.py && python3 _src/build.py
(les prix affichés sur les pages modules sont dans modules_data.py, champ price, et l'accueil dans
_src/pages/index.html).
"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from icons import svg, page_hero, CTA
from modules_data import MODULES

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
BY = {m['id']: m for m in MODULES}

BASE = 249          # ApixPOS + 1 poste complet (décidé)
POSTE_COMPLET = 99  # back-office + caisse
POSTE_CAISSE = 69   # caisse seule : caisse, tablette, téléphone ou écran de cuisine
SECOURS = 99        # serveur de secours local
GROUPE = 99         # espace groupe, par restaurant relié
MISE_EN_SERVICE = 1500
MOIS_ANNUEL = 10    # payé à l'année : 10 mois facturés pour 12
ACHAT_MOIS = 24     # achat : 24 mois du prix mensuel
MAINTENANCE = 20    # % de l'achat, par an, à partir de la 2e année

MODS = [  # (id, libellé, prix)
 ('reporting', 'ApixReporting (rapports)', 99), ('stock', 'ApixStock', 99), ('stock-pro', 'ApixStock Pro (ApixStock inclus)', 249),
 ('kds', 'ApixKDS (écran de cuisine)', 149), ('order', 'ApixOrder (QR code)', 149), ('go', 'ApixGo (emporter et livraison)', 199),
 ('club', 'ApixClub (fidélité)', 149), ('book', 'ApixBook (réservations)', 99), ('team', 'ApixTeam (personnel)', 199),
 ('fin', 'ApixFin (comptabilité)', 199), ('retail', 'ApixRetail (boutique)', 149), ('pool', 'ApixPool (billard)', 149),
 ('kiosk', 'ApixKiosk (par borne, 149 DH dès la 3e)', 199), ('bowl', 'ApixBowl (bowling, ApixBook compris)', 499),
]
P = {i: p for i, _, p in MODS}

# Packs : (clé, nom, description, postes complets en plus de la base, postes caisse, modules, prix du pack, vedette)
PACKS = [
 ('cafe', 'Café / Snack', 'Pour le comptoir et la vente rapide.', 0, 1, ['reporting'], 349, False),
 ('restaurant', 'Restaurant', 'Pour la salle, la cuisine et vos habitués.', 0, 2, ['reporting', 'stock', 'club'], 599, True),
 ('restaurant-pro', 'Restaurant Pro', 'Pour piloter toute la maison, de la cuisine à la compta.', 1, 3,
  ['stock-pro', 'kds', 'order', 'go', 'team', 'fin', 'reporting'], 1349, False),
 ('boutique', 'Boutique', 'Pour les boutiques, épiceries et supérettes.', 0, 1, ['retail', 'stock', 'club'], 549, False),
 ('jeux', 'Salle de jeux', 'Pour les salles de billard et les cafés avec billard.', 0, 1, ['pool', 'reporting'], 449, False),
]
HOTEL = [(15, 490), (40, 990), (80, 1690)]  # jusqu'à N chambres : prix ; au-delà : devis
HOTEL_RESTO = 0.30                            # remise sur le pack Restaurant pour le restaurant de l'hôtel

fmt = lambda n: f'{n:,}'.replace(',', ' ') + ' DH'
def price(n, tag='strong'):
    return f'<{tag} data-month="{fmt(n)}" data-year="{fmt(n * MOIS_ANNUEL)}">{fmt(n)}</{tag}>'
PER = '<span class="per" data-month="HT / mois" data-year="HT / an">HT / mois</span>'

def postes(full, pos):
    f, c = 1 + full, pos
    return f"{f + c} postes : {f} complet{'s' if f > 1 else ''} + {c} caisse{'s' if c > 1 else ''}"

def plan(key, name, desc, full, pos, mods, pack, featured):
    total = BASE + full * POSTE_COMPLET + pos * POSTE_CAISSE + sum(P[m] for m in mods)
    lis = [f'<li>ApixPOS : caisse, plan de salle, rapport Z</li>', f'<li>{postes(full, pos)}</li>']
    lis += [f'<li><a href="{BY[m]["slug"]}.html">{BY[m]["name"]}</a> · {BY[m]["badge"][0].lower() + BY[m]["badge"][1:]}{" <em>(à venir, inclus dès son lancement)</em>" if BY[m].get("soon") else ""}</li>' for m in mods]
    cls = 'plan plan--featured' if featured else 'plan'
    btn = 'btn--white' if featured else 'btn--ghost-dark'
    save = f'<p class="plan__save{"" if featured else " plan__save--dark"}">Module par module : <s>{fmt(total)}</s> · {fmt(total - pack)} économisés chaque mois</p>'
    tag = '<span class="plan__tag">Recommandé</span>' if featured else ''
    return f'''
      <div class="{cls} reveal">{tag}
        <h3>{name}</h3>
        <p class="plan__desc">{desc}</p>
        <div class="plan__price">{price(pack)}{PER}</div>
        {save}
        <ul>{''.join(lis)}</ul>
        <a href="inscription.html?pack={key}" class="btn {btn} btn--block">Demander un accès</a>
      </div>'''

def option(ic, c, label, prix, href=None):
    lab = f'<a href="{href}">{label}</a>' if href else label
    return f'<div class="option"><span class="module__icon module__icon--sm {c}">{svg(ic)}</span><span>{lab}</span><strong>{prix}</strong></div>'

packs1 = ''.join(plan(*p) for p in PACKS[:3])
packs2 = ''.join(plan(*p) for p in PACKS[3:])
base_opts = ''.join([
  option('caisse', 'c1', 'ApixPOS, la base (1 poste complet inclus)', fmt(BASE), 'logiciel-caisse-restaurant.html'),
  option('caisse', 'c2', 'Poste complet supplémentaire (gestion + caisse)', fmt(POSTE_COMPLET)),
  option('phone', 'c3', 'Poste caisse (caisse, tablette, téléphone ou écran de cuisine)', fmt(POSTE_CAISSE)),
  option('setup', 'c6', 'Serveur de secours local (bascule automatique)', fmt(SECOURS)),
])
mod_opts = ''.join(option(BY[i]['ic'], BY[i]['c'], lab, fmt(p), BY[i]['slug'] + '.html') for i, lab, p in MODS if not BY[i].get('soon'))
SOON = [m for m in MODULES if m.get('soon')]
soon_opts = ''.join(f'<div class="option option--soon"><span class="module__icon module__icon--sm {m["c"]}">{svg(m["ic"])}</span><span><a href="{m["slug"]}.html">{m["name"]} ({m["badge"][0].lower() + m["badge"][1:]})</a></span><strong>À venir</strong></div>' for m in SOON)
mod_opts += option('multi', 'c8', 'Espace groupe (par restaurant relié)', fmt(GROUPE))
tiers = ''.join(f'<div>{price(p)}{PER}<small>{"jusqu" if k == 0 else "de " + str(HOTEL[k-1][0] + 1) + " à"}{"’à" if k == 0 else ""} {n} chambres</small></div>'
                for k, (n, p) in enumerate(HOTEL))
resto_price = round(PACKS[1][6] * (1 - HOTEL_RESTO))
ex_pack = PACKS[1][6]; ex_achat = ex_pack * ACHAT_MOIS; ex_maint = round(ex_achat * MAINTENANCE / 100)

hero = page_hero('Tarifs',
  'Des tarifs simples, <span class="typed" data-words="sans surprise|adaptés à votre métier|sans matériel imposé"><span class="typed__text">sans surprise</span></span>',
  f"Prix hors taxes, par établissement. Choisissez le pack de votre métier, ou composez votre offre à partir de la caisse à {BASE} DH. Payez à l'année et profitez de 2 mois offerts.",
  '<span>Tarifs</span>')

html = f'''<!--
title: Tarifs du logiciel de caisse et de gestion – dès {BASE} DH HT / mois | Apixius
description: Tarifs Apixius : caisse ApixPOS dès {BASE} DH HT par mois, packs Café {PACKS[0][6]} DH, Restaurant {PACKS[1][6]} DH, Restaurant Pro, Boutique et Salle de jeux, hôtel dès {HOTEL[0][1]} DH. Modules à la carte, 2 mois offerts à l'année.
active: tarifs
js: tarifs.js
-->
{hero}
<!-- ========== PACKS ========== -->
<section class="section section--top">
  <div class="container">
    <div class="billing reveal" role="group" aria-label="Période de facturation">
      <button type="button" class="billing__btn is-active" data-period="month">Mensuel</button>
      <button type="button" class="billing__btn" data-period="year">Annuel <em>2 mois offerts</em></button>
    </div>
    <div class="section__head reveal">
      <span class="eyebrow">Packs par métier</span>
      <h2>Restaurants, cafés et snacks</h2>
    </div>
    <div class="pricing">{packs1}
    </div>
    <div class="section__head section__head--gap reveal">
      <span class="eyebrow">Packs par métier</span>
      <h2>Commerces et salles de jeux</h2>
    </div>
    <div class="pricing pricing--2">{packs2}
    </div>
    <p class="pricing__note reveal">Un poste <strong>complet</strong> donne accès à la gestion et à la caisse ; un poste <strong>caisse</strong> sert à vendre (PC, tablette, téléphone ou écran de cuisine).</p>
  </div>
</section>

<!-- ========== PACK HÔTEL ========== -->
<section class="section section--soft" id="hotel">
  <div class="container hotel">
    <div class="hotel__text reveal">
      <span class="module__icon c5">{svg('hotel')}</span>
      <span class="eyebrow">ApixStay · hôtels et riads</span>
      <h2>Le logiciel de gestion hôtelière, au prix d'un petit établissement</h2>
      <p>Plan des chambres, réservations, compte de séjour, fiches de police, ménage et réservation en ligne. <a href="logiciel-gestion-hotel-riad.html">Voir toutes les fonctionnalités d'ApixStay →</a></p>
      <div class="hotel__price hotel__price--3">{tiers}</div>
      <p class="hotel__note">Plus de {HOTEL[-1][0]} chambres : sur devis. Vous avez aussi un restaurant ? Le pack Restaurant est à <strong>{resto_price} DH</strong> au lieu de {PACKS[1][6]} DH (−{int(HOTEL_RESTO * 100)} %).</p>
    </div>

    <div class="calc reveal">
      <h3>Simulez votre abonnement</h3>
      <label class="calc__label" for="rooms">Nombre de chambres : <output id="roomsOut">12</output></label>
      <input type="range" id="rooms" min="1" max="100" value="12">
      <label class="calc__check"><input type="checkbox" id="resto"> J'ai aussi un restaurant (pack Restaurant à {resto_price} DH)</label>
      <div class="calc__lines" id="calcLines"></div>
      <div class="calc__total"><span>Total estimé</span><strong id="calcTotal">{fmt(HOTEL[0][1])}</strong><small id="calcPer">HT / mois</small></div>
      <a href="inscription.html?type=devis&amp;pack=hotel" class="btn btn--primary btn--block">Demander un devis hôtel</a>
    </div>
  </div>
</section>
<script>window.APIX_HOTEL = {{ tiers: {[list(t) for t in HOTEL]}, resto: {resto_price} }};</script>

<!-- ========== SUR MESURE ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Sur mesure</span>
      <h2>Composez votre offre</h2>
      <p>Partez de la caisse et ajoutez les postes et les modules dont vous avez besoin. Prix HT par mois et par établissement.</p>
    </div>
    <h3 class="options__title reveal">La base et les postes</h3>
    <div class="options reveal">{base_opts}</div>
    <h3 class="options__title reveal">Les modules</h3>
    <div class="options reveal">{mod_opts}</div>
    <h3 class="options__title reveal">Bientôt disponibles</h3>
    <p class="options__note reveal">Ces modules sont en cours de finalisation : leur tarif sera communiqué au lancement. <a href="inscription.html?type=acces">Soyez prévenu en premier →</a></p>
    <div class="options reveal">{soon_opts}</div>
  </div>
</section>

<!-- ========== ABONNEMENT OU ACHAT ========== -->
<section class="section section--soft">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Abonnement ou achat</span>
      <h2>Payez comme vous préférez</h2>
    </div>
    <div class="mini-grid mini-grid--3">
      <div class="mini reveal"><span class="module__icon c1">{svg('clock')}</span><h3>Au mois</h3><p>Le prix affiché, chaque mois. Vous ajoutez ou retirez un module quand vous voulez.</p></div>
      <div class="mini reveal"><span class="module__icon c3">{svg('percent')}</span><h3>À l'année</h3><p>Vous payez {MOIS_ANNUEL} mois pour 12 : 2 mois offerts. Exemple : pack Restaurant à {fmt(ex_pack * MOIS_ANNUEL)} HT par an.</p></div>
      <div class="mini reveal"><span class="module__icon c7">{svg('star')}</span><h3>En achat</h3><p>{ACHAT_MOIS} mois du prix mensuel, avec 1 an de mises à jour compris, puis une maintenance de {MAINTENANCE} % par an. Exemple : pack Restaurant à {fmt(ex_achat)}, puis {fmt(ex_maint)} par an.</p></div>
    </div>
  </div>
</section>

<!-- ========== CONDITIONS ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Bon à savoir</span>
      <h2>Nos conditions, en toute transparence</h2>
    </div>
    <div class="mini-grid mini-grid--3">
      <div class="mini reveal"><span class="module__icon c1">{svg('star')}</span><h3>Essai gratuit</h3><p>Testez Apixius pendant 14 jours, sans carte bancaire.</p></div>
      <div class="mini reveal"><span class="module__icon c3">{svg('setup')}</span><h3>Mise en service</h3><p>{fmt(MISE_EN_SERVICE)} HT, une seule fois : installation, paramétrage et formation de 2 heures. Import de votre carte, intervention sur place et formation en plus : sur devis.</p></div>
      <div class="mini reveal"><span class="module__icon c2">{svg('multi')}</span><h3>Plusieurs établissements</h3><p>L'espace groupe réunit vos restaurants dans les mêmes rapports, avec un catalogue commun : {fmt(GROUPE)} par restaurant relié.</p></div>
      <div class="mini reveal"><span class="module__icon c7">{svg('gift')}</span><h3>Clients pilotes</h3><p>−30 % pendant 12 mois pour les 10 premiers clients, en échange d'un témoignage.</p></div>
      <div class="mini reveal"><span class="module__icon c4">{svg('materiel')}</span><h3>Matériel</h3><p>Aucun matériel imposé : Apixius fonctionne sur votre PC, votre tablette ou votre téléphone. Imprimantes et tiroir-caisse sur devis, facturés à part.</p></div>
      <div class="mini reveal"><span class="module__icon c5">{svg('support')}</span><h3>Toujours en service</h3><p>La caisse continue sans internet. Avec le serveur de secours local ({fmt(SECOURS)} / mois), elle bascule toute seule si un poste tombe.</p></div>
    </div>
  </div>
</section>

<!-- ========== FAQ ========== -->
<section class="section section--soft">
  <div class="container faq-wrap">
    <div class="section__head section__head--left reveal">
      <span class="eyebrow">Questions fréquentes</span>
      <h2>Tout savoir sur nos tarifs</h2>
      <p>Une autre question ? Écrivez-nous, nous répondons rapidement.</p>
      <a href="contact.html" class="btn btn--primary">Nous contacter</a>
    </div>
    <div class="faq reveal">
      <details open><summary>Combien coûte un logiciel de caisse pour restaurant ?</summary><p>Avec Apixius, la caisse ApixPOS coûte {BASE} DH HT par mois, avec un poste complet, le plan de salle et le rapport Z. Le pack Restaurant, avec 3 postes, le stock, la fidélité et les rapports, coûte {PACKS[1][6]} DH HT par mois.</p></details>
      <details><summary>Les prix sont-ils HT ou TTC ?</summary><p>Tous nos prix sont affichés hors taxes (HT), par établissement. La TVA s'ajoute selon la réglementation en vigueur.</p></details>
      <details><summary>Quelle différence entre un poste complet et un poste caisse ?</summary><p>Un poste complet donne accès à la gestion (produits, rapports, réglages) et à la caisse. Un poste caisse sert seulement à vendre : une caisse, une tablette de serveur, un téléphone ou un écran de cuisine.</p></details>
      <details><summary>Puis-je changer de pack ou ajouter un module ?</summary><p>Oui, à tout moment. Vous pouvez aussi partir de la caisse seule et ajouter les modules un par un.</p></details>
      <details><summary>Comment fonctionne l'abonnement annuel ?</summary><p>Vous payez {MOIS_ANNUEL} mois au lieu de 12 : 2 mois sont offerts par rapport au paiement mensuel.</p></details>
      <details><summary>Peut-on acheter le logiciel au lieu de s'abonner ?</summary><p>Oui. L'achat coûte {ACHAT_MOIS} mois du prix mensuel et comprend 1 an de mises à jour. Ensuite, la maintenance annuelle ({MAINTENANCE} % de l'achat) garde votre licence active, avec les mises à jour et les sauvegardes.</p></details>
      <details><summary>Que comprend la mise en service ?</summary><p>L'installation, le paramétrage de vos modules et une formation de 2 heures, pour {fmt(MISE_EN_SERVICE)} HT une seule fois. L'import de votre carte, une intervention sur place ou une formation plus longue sont sur devis.</p></details>
      <details><summary>Le matériel de caisse est-il compris ?</summary><p>Non. Apixius fonctionne sur votre matériel existant : PC tactile, tablette Android ou téléphone, et imprimante de tickets réseau. Si besoin, nous vous proposons un devis pour le matériel.</p></details>
    </div>
  </div>
</section>
{CTA}'''

open(os.path.join(ROOT, '_src/pages/tarifs.html'), 'w').write(html)
print('ok tarifs.html')
