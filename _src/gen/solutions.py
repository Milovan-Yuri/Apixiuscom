"""Page Solutions v2 : modules renommés (ApixStock, ApixKDS…), groupés par usage.
Une capture img/apercus/pos/<id>.(webp|png) remplace automatiquement la maquette."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
from icons import I, svg, page_hero, CTA

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from modules_data import MODULES as _MD
SLUG = {m['id']: m['slug'] for m in _MD}
I.update({
 'kds': '<rect x="2" y="4" width="20" height="13" rx="2"/><path d="M8 21h8M12 17v4M12 7c-1.5 1.5-2 2.6-2 3.6a2 2 0 0 0 4 0c0-1-.5-2.1-2-3.6Z"/>',
 'go': '<path d="M5 17a2 2 0 1 0 0 .01M19 17a2 2 0 1 0 0 .01M7 17h8l2-6h-5l-2 3H5M14 7h3l2 4"/>',
 'retail': '<path d="M6 7h12l1 14H5L6 7Z"/><path d="M9 7a3 3 0 0 1 6 0M9 12v4M12 12v4M15 12v4"/>',
 'qr': '<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><path d="M14 14h3v3M21 14v7h-4M17 21v-2"/>',
 'stockpro': '<path d="M21 8 12 3 3 8v8l9 5 9-5V8Z"/><path d="m3 8 9 5 9-5M12 13v8M16.5 5.5l-9 5"/>',
 'fin': '<rect x="3" y="6" width="18" height="13" rx="2"/><path d="M3 10h18M7 15h4M16 3v3M8 3v3"/>',
 'resto': '<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v8a2 2 0 0 1-2 2M17 21V3c-2 1-3 4-3 8h3"/>',
})
CHECK = svg('check')

def tags(main, extra=None):
    t = f'<span class="tag tag--main">{main}</span>'
    if extra: t += f'<span class="tag">{extra}</span>'
    return t

M = [
 dict(id='caisse', ic='caisse', c='c1', name='ApixPOS', sub='La caisse, incluse dans toutes les offres', shot='caisse-commande', shot2='caisse-salle',
  h='La caisse qui suit le rythme du service',
  p="Prise de commande et encaissement, de la salle au comptoir. ApixPOS fonctionne sur PC tactile, tablette et téléphone, et continue de prendre les commandes quand internet ou le serveur sont coupés.",
  f=["Plan de salle par zone, statut des tables, minuterie et plusieurs additions par table",
     "Prise de commande tactile : familles, options et menus, envoi en cuisine par poste",
     "Plusieurs modes de paiement, partage de l'addition, remises, comptes clients, factures et avoirs",
     "Corrections tracées : rien ne s'efface sans trace, tickets chaînés",
     "Fond de caisse, rapports X et Z, tableau de bord du jour",
     "Travail hors ligne : la commande part dès le retour du réseau"],
  who='Restaurants, cafés, bars, snacks, fast-foods',
  t=tags('Inclus dans tous les packs', 'Caisse supplémentaire : 99 DH / mois'),
  rows=[]),
 dict(group='Restauration', gtext="Du bon en cuisine à la livraison, chaque commande suit le même circuit.",
  id='kds', ic='kds', c='c7', name='ApixKDS', sub='Écran de cuisine', shot='kds',
  h='Les bons de cuisine sur un écran, plus sur papier',
  p="Les commandes de la salle, du QR code et de la vente à emporter arrivent en cuisine par poste de préparation. Le serveur est prévenu sur sa caisse quand c'est prêt.",
  f=["Bons par poste de préparation, plats « à suivre » en attente de réclame",
     "Couleurs selon le temps d'attente", "Plat ou bon entier « prêt » d'un geste",
     "Vue « Passe » : ce qui est prêt à servir", "Rapports : temps de préparation, attente et retards"],
  who='Restaurants avec cuisine',
  t=tags('En option : 100 DH / mois', 'Par écran de cuisine'), rows=[]),
 dict(id='order', ic='qr', c='c2', name='ApixOrder', sub='Commande par QR code', shot='order',
  h='Vos clients commandent depuis leur table',
  p="Le client scanne le QR code de sa table, consulte la carte et commande. Un serveur valide sur la caisse, ou la commande est acceptée automatiquement.",
  f=["Un QR code par table, carte toujours à jour avec la caisse", "Validation par un serveur ou acceptation automatique",
     "Boutons « Appeler un serveur » et « Demander l'addition »", "Suivi de la commande par le client : en préparation, prête",
     "Rapports dédiés"],
  who='Restaurants, cafés, terrasses',
  t=tags('Inclus dans le pack Pro', 'En option : 100 DH / mois'), rows=[]),
 dict(id='go', ic='go', c='c4', name='ApixGo', sub='À emporter et livraison', shot='go',
  h='La vente à emporter et la livraison, sans cahier',
  p="Toutes les commandes à emporter et en livraison sur un tableau de suivi, avec l'heure souhaitée, le téléphone, l'adresse et le livreur.",
  f=["Commandes à emporter et en livraison, heure souhaitée, téléphone et adresse",
     "Zones de livraison avec frais, livreurs et argent à récupérer",
     "Tableau de suivi : en préparation, prêtes, en livraison, remises",
     "Commande en ligne sans commission, heure différée", "Commandes des plateformes saisies, commission dans les rapports"],
  who='Restaurants, snacks, pizzerias, dark kitchens',
  t=tags('En option : 100 DH / mois'), rows=[]),
 dict(id='kiosk', ic='kiosk', c='c8', name='ApixKiosk', sub='Borne de commande',
  h='La borne de commande en libre-service',
  p="Le client choisit ses plats sur un écran tactile, paie au comptoir et reçoit un numéro d'appel. La borne lit la carte de la caisse en direct.",
  f=["Carte avec photos, options et menus étape par étape, en arabe de droite à gauche", "Bon « À payer » avec numéro : rien n'est une vente avant le paiement",
     "Écran d'appel « En préparation » et « Prêt » sur une télévision", "Propositions de vente : passer en menu, ajouter une boisson",
     "Fidélité ApixClub et produits « Épuisé »"],
  who='Fast-foods, snacks, cafés, boulangeries, food courts',
  t='', rows=[('Commande 42', 'Sur place · 2 menus · à payer au comptoir'), ('Commande 41', 'À emporter · en préparation'), ('Commande 40', 'Prête · appelée sur l\'écran')]),
 dict(group='Stock & commerce', gtext="Chaque vente met à jour votre stock, du simple suivi jusqu'aux achats fournisseurs.",
  id='stock', ic='stock', c='c3', name='ApixStock', sub='Stock simple', shot='stock',
  h="Sachez toujours ce qu'il vous reste",
  p="Suivez un produit en un clic : il sort du stock à chaque vente. Les niveaux s'affichent même sur les touches de la caisse.",
  f=["Sortie automatique du stock à chaque vente", "Entrées de marchandise, pertes et corrections avec motif",
     "Inventaire à l'aveugle, même sur téléphone", "Coût moyen pondéré et stock à la fin d'un jour"],
  who='Restaurants, cafés, commerces',
  t=tags('Inclus dès le pack Essentiel'), rows=[]),
 dict(id='stock-pro', ic='stockpro', c='c6', name='ApixStock Pro', sub='Stock avancé et achats', shot='stock-pro',
  h='Maîtrisez vos coûts matière et vos achats',
  p="Tout ApixStock, plus les recettes, plusieurs lieux de stock et le circuit fournisseur complet. Vous connaissez le coût réel de chaque plat.",
  f=["Recettes et sous-recettes : coût de revient, food cost, rendement", "Plusieurs lieux de stock et transferts",
     "Fournisseurs, bons de commande proposés selon les seuils, réceptions et retours",
     "Factures fournisseurs comparées aux commandes et réceptions", "Production de préparations, lots et dates limites"],
  who='Restaurants avec cuisine de production, groupes, épiceries',
  t=tags('Inclus dans le pack Pro', 'En option : 100 DH / mois'), rows=[]),
 dict(id='retail', ic='retail', c='c5', name='ApixRetail', sub='Commerce de détail', shot='retail',
  h='Une caisse pensée pour le magasin',
  p="La caisse boutique d'Apixius : scan des codes-barres, déclinaisons d'articles et vente au poids, avec le même stock que le reste du logiciel.",
  f=["Scan des codes-barres, saisie « 3*code », ventes mises en attente", "Déclinaisons d'un même article : taille, couleur…",
     "Retours, échanges et bons d'achat", "Étiquettes avec codes-barres internes", "Produits au poids : lecture des étiquettes de balance"],
  who='Boutiques, épiceries, supérettes',
  t=tags('En option : 100 DH / mois'), rows=[]),
 dict(group='Hébergement & loisirs', gtext="Des modules métiers reliés à la caisse : la chambre, la réservation et la partie de billard arrivent sur la bonne addition.",
  id='stay', ic='hotel', c='c5', name='ApixStay', sub='Hôtel et riad', shot='stay', shot2='stay-plan',
  h='La réception de votre hôtel ou riad',
  p="Chambres, réservations, arrivées et départs sur un seul écran. Le restaurant et le bar de l'hôtel utilisent la même caisse : les consommations passent sur la chambre.",
  f=["Plan des chambres jour par jour, sans surréservation possible", "Arrivées, départs, clients présents et changement de chambre",
     "Compte de séjour : nuits, consommations « sur la chambre », solde au départ",
     "Fiches de police et fichier de déclaration du jour", "Ménage sur téléphone, maintenance et objets trouvés"],
  who="Hôtels, riads, maisons d'hôtes, avec ou sans restaurant",
  t=tags("Pack Hôtel : 399 DH / mois jusqu'à 10 chambres", '+35 DH par chambre au-delà'), rows=[]),
 dict(id='book', ic='booking', c='c3', name='ApixBook', sub='Réservations de tables', shot='book',
  h='Le carnet de réservations, enfin clair',
  p="Toutes vos réservations de tables, midi et soir, sur une liste ou un planning. À l'arrivée du client, la réservation installe la table en caisse.",
  f=["Liste et planning par table, services midi et soir, calendrier du mois",
     "Proposition de tables libres, même regroupées, et liste d'attente",
     "Réservation en ligne par le client, avec rappel par e-mail",
     "Acompte sur le compte client et taux d'absence dans les rapports"],
  who='Restaurants qui prennent des réservations',
  t=tags('En option : 100 DH / mois'), rows=[]),
 dict(id='pool', ic='billard', c='c8', name='ApixPool', sub='Billard', shot='pool',
  h="L'addition suit le joueur",
  p="Pour les salles de billard et les cafés avec billard : chaque partie ou location à l'heure va automatiquement sur la bonne addition.",
  f=["Partie ou location à l'heure, minimum et arrondi réglables",
     "Qui a perdu paie, ou partage : la partie va sur la bonne addition",
     "File d'attente par type de table, le suivant prend la place du perdant",
     "Rapports : parties, taux d'occupation, historique d'un client"],
  who='Salles de billard, cafés avec billard',
  t=tags('En option : 150 DH / mois', 'Toutes les tables incluses'), rows=[]),
 dict(id='bowl', ic='bowl', c='c2', name='ApixBowl', sub='Bowling et loisirs',
  h='Les pistes de bowling dans la caisse',
  p="Pistes de bowling et salles louées à l'heure (karaoké, PS5, réalité virtuelle) : ouverture, parties, chaussures, réservations, anniversaires et contrôle du soir.",
  f=["Pistes sur le plan de salle, états calculés tout seuls", "Ouverture sur un écran : joueurs, parties ou durée, chaussures par pointure",
     "Réservations en ligne sans doublon, ApixBook compris", "Anniversaires et entreprises : devis, dossier d'événement, fiche du jour",
     "Contrôle du soir : parties comptées et parties vendues"],
  who='Bowlings, complexes de loisirs, hôtels et golfs',
  t='', rows=[('Piste 3', 'En jeu · 5 joueurs · fin prévue 19:40'), ('Piste 4', 'Réservée · 20:00 · anniversaire'), ('Karaoké 1', "À l'heure · 45 min restantes")]),
 dict(id='pass', ic='pass', c='c5', name='ApixPass', sub='Billetterie',
  h="L'entrée et le bar sur le même billet",
  p="Le client paie son entrée à la porte et reçoit un billet avec un QR code, qui paie ensuite ses consommations au bar ou à table.",
  f=["Billets par formule vendus à la porte, imprimés ou envoyés sur le téléphone", "Contrôle à l'entrée : écran vert ou rouge",
     "Montant à consommer déduit de la note au bar", "L'argent compté une seule fois : avance, puis vente"],
  who='Clubs, beach clubs, piscines, rooftops, parcs de jeux',
  t='', rows=[('Entrée + 150', 'Billet n° 218 · reste 90 DH'), ('Entrée + 1 conso', 'Billet n° 219 · entré à 23:42'), ('Contrôle', 'Déjà entré · 23:15')]),
 dict(group='Clients, équipe & pilotage', gtext="Vos clients, votre équipe et vos chiffres, au même endroit que votre activité.",
  id='club', ic='fidelite', c='c7', name='ApixClub', sub='Fidélité',
  h='Faites revenir vos clients',
  p="Le club de fidélité de votre établissement : points sur chaque ticket, cadeaux posés en caisse comme une remise, et une page en ligne pour chaque membre.",
  f=["Points sur chaque ticket, bonus, plafond et expiration", "Cadeaux contre des points et offres : bienvenue, anniversaire…",
     "Page en ligne du membre, inscription en ligne, QR code sur le ticket", "Carte membre, niveaux et parrainage",
     "Relances par e-mail, avec l'accord du client"],
  who='Restaurants, cafés, commerces',
  t=tags('Inclus dans le pack Pro', 'En option : 50 DH / mois'),
  rows=[('Karim B.', 'Niveau Or · 320 points'), ('Salma E.', 'Cadeau disponible : café offert'), ('Youssef A.', 'Parrainage · +50 points')]),
 dict(id='team', ic='rh', c='c4', name='ApixTeam', sub='Personnel', shot='team',
  h='Une équipe bien organisée',
  p="Fiches, pointage, planning et heures de l'équipe, là où elle travaille déjà : sur la caisse.",
  f=["Pointage par code sur la caisse, heures calculées, corrections avec motif", "Planning de la semaine publié à l'équipe, remplacements",
     "Absences et congés : solde, ancienneté, jours fériés", "Avances depuis la caisse et relevé du mois : heures, heures sup., nuit",
     "Coût du personnel face au chiffre d'affaires"],
  who='Tous les établissements avec une équipe',
  t=tags('Inclus dans le pack Gestion', 'En option : 150 DH / mois'), rows=[]),
 dict(id='reporting', ic='rapports', c='c6', name='ApixReporting', sub='Rapports détaillés', shot='reporting',
  h='Vos ventes sous tous les angles',
  p="Des rapports à la carte : glissez les champs en ligne ou en colonne, enregistrez vos rapports et recevez-les automatiquement par e-mail.",
  f=["Tableau croisé : famille, produit, serveur, heure, TVA…", "Périodes rapides et rapports enregistrés",
     "Export PDF, Excel et CSV pour le comptable, journal des ventes", "Envoi automatique par e-mail après chaque Z, chaque jour, semaine ou mois"],
  who='Gérants et comptables',
  t=tags('En option : 50 DH / mois', 'Inclus dans le pack Gestion'), rows=[]),
 dict(id='fin', ic='fin', c='c1', name='ApixFin', sub='Pont comptable',
  h='Le pont entre votre caisse et votre comptable',
  p="Les écritures sont tirées des rapports Z, vos dépenses, votre banque et votre trésorerie sont suivies, et vous voyez votre résultat du mois.",
  f=["Écritures tirées des Z, mois validé puis figé, export FEC, CSV et Excel", "Dépenses avec photo du justificatif, paiement des fournisseurs et lettrage",
     "Banque, remises d'espèces, règlements par carte et trésorerie prévue", "Import et rapprochement des relevés bancaires",
     "TVA à déclarer, résultat du mois et budget comparé au réalisé"],
  who='Restaurants, cafés, hôtels, et leur comptable',
  t='', rows=[('Mois de mars', 'Validé · export FEC prêt'), ('TVA à déclarer', 'Par taux, sur la période'), ('Trésorerie', 'Prévue à 7, 30, 60 et 90 jours')]),
 dict(id='tap', ic='tap', c='c3', name='ApixTap', sub='Paiement',
  h="L'addition payée sur le téléphone",
  p="Le client scanne le QR code de l'addition et paie tout, sa part ou un montant libre, avec un pourboire. La caisse envoie aussi le montant au terminal de paiement.",
  f=["QR code sur l'addition, paiement par parts ou montant libre", "Pourboire versé au serveur de la table",
     "Carte saisie chez le prestataire : Apixius ne la voit jamais", "Caisse reliée au terminal de paiement"],
  who='Restaurants, cafés, fast-foods',
  t='', rows=[('Table 12', 'Payé 1/3 · 140 DH + pourboire'), ('Table 7', 'Addition réglée sur téléphone'), ('Terminal', 'Montant envoyé · 385 DH')]),
]

_P = {x['id']: x['price'] for x in _MD}
_SOON = {x['id'] for x in _MD if x.get('soon')}
for _m in M:
    if _m['id'] in _P: _m['t'] = tags(*_P[_m['id']])
    if _m['id'] in _SOON:
        _m['soon'] = True
        _m['t'] = tags('À venir', 'Pas encore ouvert à la vente')
        _m['sub'] = _m['sub'] + ' · à venir'

def visual(m):
    if m.get('shot'):
        two = m.get('shot2')
        main = f'''      <figure class="shot">
        <div class="shot__bar"><i></i><i></i><i></i><span>{m['name']}</span></div>
        <img src="img/apercus/{m['shot']}.webp" alt="Écran {m['name']} (données de démonstration)" loading="lazy" width="1200">
      </figure>'''
        if two:
            main += f'''
      <figure class="shot shot--mini">
        <img src="img/apercus/{two}.webp" alt="Autre écran {m['name']} (données de démonstration)" loading="lazy" width="1200">
      </figure>'''
        return main
    rows = '\n'.join(f'          <li><b class="dot {m["c"]}"></b><div><strong>{a}</strong><small>{b}</small></div></li>' for a, b in m['rows'])
    live = '<i class="live live--soon">Bientôt</i>' if m.get('soon') else '<i class="live">En direct</i>'
    return f'''      <div class="app-card">
        <div class="app-card__head"><span class="module__icon module__icon--sm {m['c']}">{svg(m['ic'])}</span><strong>{m['name']}</strong>{live}</div>
        <ul class="app-card__rows">
{rows}
        </ul>
      </div>'''

out = [f'''<!--
title: Solutions – ApixPOS, ApixKDS, ApixStock, ApixStay, ApixPool… | Apixius
description: Tous les modules d'Apixius : caisse, écran de cuisine, commande par QR code, livraison, stock, commerce, hôtel, réservations, billard, bowling, borne de commande, fidélité, personnel, rapports et comptabilité.
active: solutions
-->''']
out.append(page_hero('Nos solutions',
  'Tous vos outils de gestion, <span class="typed" data-words="enfin connectés|dans un seul logiciel|accessibles partout"><span class="typed__text">enfin connectés</span></span>',
  "Une caisse au centre, et des modules que vous ajoutez selon votre métier. Ils partagent les mêmes données : une vente met à jour le stock, la cuisine, la note de la chambre et vos rapports.",
  '<span>Solutions</span>'))

# Navigation
pills = '\n'.join(f'    <a href="#{m["id"]}" class="pill-link"><span class="module__icon module__icon--xs {m["c"]}">{svg(m["ic"])}</span>{m["name"]}</a>' for m in M)
out.append(f'''
<!-- ========== NAVIGATION MODULES ========== -->
<div class="pills reveal">
  <div class="container pills__inner">
{pills}
  </div>
</div>
''')

# Par métier
METIERS = [
 ('resto', 'c7', 'Restaurant & café', ['caisse', 'kds', 'order', 'go', 'club'], 'Caisse, écran de cuisine, QR code à table et livraison.'),
 ('retail', 'c5', 'Commerce & boutique', ['caisse', 'retail', 'stock', 'club'], 'Codes-barres, variantes et stock à jour à chaque vente.'),
 ('hotel', 'c3', 'Hôtel & riad', ['stay', 'book', 'caisse', 'order'], 'Chambres, réservations, et restaurant relié à la note.'),
 ('bowl', 'c8', 'Bowling & loisirs', ['bowl', 'pool', 'caisse', 'club'], 'Pistes, billard, karaoké et consommations sur la même note.'),
 ('kiosk', 'c2', 'Fast-food & snack', ['caisse', 'kiosk', 'kds', 'club'], 'Borne de commande, écran de cuisine et numéro d\'appel.'),
]
names = {m['id']: m['name'] for m in M}
cards = ''
for ic, c, title, mods, txt in METIERS:
    chips = ''.join(f'<a href="#{x}">{names[x]}</a>' for x in mods)
    cards += f'''      <div class="metier reveal"><span class="module__icon {c}">{svg(ic)}</span><h3>{title}</h3><p>{txt}</p><div class="metier__mods">{chips}</div></div>
'''
out.append(f'''<!-- ========== PAR MÉTIER ========== -->
<section class="section section--metiers">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Par métier</span>
      <h2>Quels modules pour votre établissement ?</h2>
      <p>Quelques combinaisons courantes. Vous pouvez ajouter ou retirer un module à tout moment.</p>
    </div>
    <div class="metiers">
{cards}    </div>
  </div>
</section>
''')

rev = False
for m in M:
    if 'group' in m:
        out.append(f'''<!-- ========== {m['group'].upper()} ========== -->
<div class="feature-group reveal" id="groupe-{m['id']}">
  <div class="container"><span class="eyebrow">Modules</span><h2>{m['group']}</h2><p>{m['gtext']}</p></div>
</div>
''')
    lis = '\n'.join(f'          <li><span>{CHECK}</span>{x}</li>' for x in m['f'])
    cls = 'feature' + (' feature--rev section--soft' if rev else '')
    out.append(f'''<section class="{cls}" id="{m['id']}">
  <div class="container feature__inner">
    <div class="feature__text reveal">
      <span class="module__icon {m['c']}">{svg(m['ic'])}</span>
      <span class="eyebrow">{m['name']} · {m['sub']}</span>
      <h2>{m['h']}</h2>
      <p>{m['p']}</p>
      <ul class="feature__list">
{lis}
      </ul>
      <p class="feature__for"><strong>Pour qui ?</strong> {m['who']}</p>
      <div class="feature__tags">{m['t']}</div>{f'<a class="feature__more" href="{SLUG[m["id"]]}.html">Toutes les fonctionnalités de {m["name"]} →</a>' if m['id'] in SLUG else ''}
    </div>
    <div class="feature__visual reveal">
{visual(m)}
      <div class="feature__blob {m['c']}"></div>
    </div>
  </div>
</section>
''')
    rev = not rev

out.append('''<!-- ========== INCLUS PARTOUT ========== -->
<section class="section">
  <div class="container">
    <div class="section__head reveal">
      <span class="eyebrow">Inclus dans tous les packs</span>
      <h2>Le socle commun à tous les modules</h2>
    </div>
    <div class="mini-grid">
      <div class="mini reveal"><span class="module__icon c6">''' + svg('rapports') + '''</span><h3>Tableau de bord</h3><p>Vos chiffres clés du jour, en temps réel.</p></div>
      <div class="mini reveal"><span class="module__icon c1">''' + svg('rh') + '''</span><h3>Utilisateurs &amp; droits</h3><p>Chaque employé n'accède qu'à ce qui le concerne.</p></div>
      <div class="mini reveal"><span class="module__icon c3">''' + svg('multi') + '''</span><h3>Multi-établissements</h3><p>Pilotez tous vos points de vente depuis un seul compte.</p></div>
      <div class="mini reveal"><span class="module__icon c2">''' + svg('support') + '''</span><h3>Support inclus</h3><p>Une équipe joignable pour vous aider au quotidien.</p></div>
    </div>
  </div>
</section>
''')
out.append(CTA)
open(os.path.join(ROOT, '_src/pages/solutions.html'), 'w').write('\n'.join(out))
print('ok', len(M), 'modules')
