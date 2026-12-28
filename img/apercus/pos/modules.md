# Apixius : les modules

Apixius est un logiciel de caisse et de gestion pour les restaurants, cafés, hôtels, commerces et salles de billard.
Il fonctionne sur PC tactile, tablette et téléphone, en ligne ou installé sur place, et continue de prendre les
commandes quand Internet ou le serveur sont coupés. Pensé d'abord pour le Maroc (dirhams, TVA, ICE, droit de timbre),
il ne fixe dans le code ni devise, ni taux de TVA, ni règle d'un pays : il s'ouvre à l'Europe, à l'Afrique et aux pays
arabes (français, anglais, arabe).

Liste établie le 28/12/2026 à partir du code (licence : `hardware/licence.py`). Les captures de ce dossier montrent
une base de démonstration entièrement fictive.

## Offre et licence

Ce que le code définit :

- **Base, toujours incluse** : ApixPOS (la caisse), le rapport Z (clôture de journée) et le plan de salle.
- **Modules en option** : chacun s'ajoute à la licence. ApixStock Pro comprend ApixStock.
- **Deux sortes de postes** : « complet » (back-office + caisse) ou « caisse seule », quel que soit l'appareil (PC,
  tablette, téléphone). La licence fixe le nombre de chaque sorte.
- **Deux formules** : abonnement ou achat définitif, toujours avec une date de validité.
- **Prix** : aucun prix ni pack commercial n'est défini dans le code du logiciel (ils relèvent du portail éditeur).

## ApixPOS : la caisse (base)

Prise de commande et encaissement, de la salle au comptoir.

- Plan de salle par zone (tables rondes, carrées…), statut des tables, minuterie, plusieurs additions par table.
- Prise de commande tactile : familles, options et menus, envoi en cuisine par point de préparation (tickets, réclames).
- Encaissement : plusieurs modes de paiement, partage de l'addition (par articles ou par parts), remises, comptes
  clients, factures et avoirs.
- Corrections tracées : annulation d'un plat envoyé, remboursement, réouverture, changement de mode de paiement ;
  rien ne s'efface sans trace, tickets chaînés.
- Fond de caisse (ouverture, entrées, sorties, clôture), rapport X et Z, tableau de bord du jour.
- Travail hors ligne : la commande part dès le retour du réseau ; serveur de secours possible.

Pour : restaurants, cafés, bars, snacks, fast-foods.

Captures : `caisse-salle.png`, `caisse-prise-de-commande.png`, `caisse-encaissement.png`, `caisse-commandes.png`,
`caisse-tableau-de-bord.png`, `caisse-rapport-z.png`, `caisse-fond-de-caisse.png`, `caisse-clients.png`,
`backoffice-tableau-de-bord.png`, `backoffice-produits.png`, `backoffice-clotures.png`, `connexion.png`.

## ApixReporting : rapports détaillés

Des rapports à la carte sur les ventes, les paiements, les corrections.

- Tableau croisé : on glisse les champs en ligne ou en colonne (famille, produit, serveur, heure, centre, TVA…).
- Périodes rapides (aujourd'hui, hier, semaine, mois) et rapports enregistrés.
- Export PDF, Excel et CSV pour le comptable ; journal des ventes tiré des Z.
- Envoi automatique par e-mail (après chaque Z, chaque jour, chaque semaine, chaque mois).

Pour : tous les établissements, gérants et comptables.

Capture : `backoffice-rapports.png`.

## ApixBook : réservations

Le carnet de réservations de tables.

- Liste et planning par table, services midi et soir, calendrier du mois.
- Proposition de tables libres (y compris tables voisines regroupées), liste d'attente.
- Réservation en ligne par le client, avec suivi, rappel par e-mail (avec son accord).
- Acompte posé sur le compte client ; arrivée qui installe la table ; taux d'absence dans les rapports.

Pour : restaurants qui prennent des réservations.

Captures : `apixbook-reservations.png`, `apixbook-planning.png`.

## ApixPool : billard

La gestion des tables de billard, où l'addition suit le joueur.

- Partie ou location à l'heure, minimum et arrondi réglables.
- Qui a perdu paie (ou partage, ou un autre payeur) : la partie va sur la bonne addition.
- File d'attente par type de table, le prochain prend la place du perdant.
- Rapports : parties, taux d'occupation, historique d'un client.

Pour : salles de billard, cafés avec billard.

Capture : `apixpool-billard.png`.

## ApixTeam : personnel

Les fiches, le pointage, le planning et les heures de l'équipe.

- Pointage par code sur la caisse, heures calculées, corrections avec motif.
- Planning de la semaine, publié à l'équipe, remplacements.
- Absences et congés (solde, ancienneté, jours fériés).
- Salaires de base, avances depuis la caisse, relevé du mois (heures, heures sup., nuit) ; coût du personnel face au
  chiffre d'affaires. Pas de calcul de paie.

Pour : tous les établissements avec une équipe.

Capture : `apixteam-planning.png`.

## ApixStock : stock simple

Le stock des produits vendus.

- Suivi d'un produit en un clic, sortie automatique à chaque vente.
- Entrées de marchandise, pertes, corrections avec motif.
- Inventaire (même sur téléphone), écarts valorisés.
- Coût moyen pondéré, valeur du stock, niveaux sur les touches de la caisse.

Pour : restaurants, cafés, commerces.

Capture : `apixstock-stock.png`.

## ApixStock Pro : stock avancé et achats (comprend ApixStock)

- Recettes et sous-recettes (coût de revient, food cost), rendement.
- Plusieurs lieux de stock et transferts.
- Fournisseurs, bons de commande (proposés selon les seuils), réceptions, retours.
- Factures fournisseurs comparées aux commandes et réceptions, production de préparations, lots et dates limites.

Pour : restaurants avec cuisine de production, groupes, épiceries.

Capture : `apixstock-pro-commandes.png`.

## ApixRetail : commerce de détail

La caisse adaptée au magasin.

- Caisse boutique : scan des codes-barres, « 3*code », ventes mises en attente.
- Déclinaisons (taille, couleur…) d'un même article.
- Retours et bons d'achat, échange.
- Étiquettes avec codes-barres internes, articles vendus au poids (balance).

Pour : boutiques, épiceries, supérettes.

Capture : `apixretail-boutique.png`.

## ApixStay : hôtel

La réception d'un petit hôtel ou riad.

- Chambres, types de chambres, plan des réservations par nuit, options et confirmations.
- Arrivées, départs, clients présents ; changement de chambre.
- Compte de séjour : nuits vendues chaque soir, consommations « sur la chambre », solde au départ.
- Fiches d'hébergement, fichier de déclaration du jour, effacement automatique des données d'identité.
- Ménage sur téléphone (chambres attribuées), maintenance et objets trouvés.

Pour : hôtels, riads, maisons d'hôtes, avec ou sans restaurant.

Captures : `apixstay-reception.png`, `apixstay-plan.png`, `apixstay-menage.png`.

## ApixKDS : écran de cuisine

Les bons de cuisine sur un écran plutôt que sur papier.

- Bons par point de préparation, plats « à suivre » en attente de réclame.
- Couleurs selon l'attente, plat ou bon entier « prêt » d'un geste.
- Vue « Passe » : ce qui est prêt à servir ; le serveur est prévenu sur sa caisse.
- Rapports : temps de préparation, attente au passe, retards.

Pour : restaurants avec cuisine.

Capture : `apixkds-ecran-cuisine.png`.

## ApixOrder : commande par QR code

Le client consulte la carte et commande depuis sa table.

- QR code par table, carte en français, arabe ou anglais.
- Commande du client validée par un serveur sur la caisse (ou acceptée automatiquement).
- « Appeler un serveur » et « Demander l'addition ».
- Suivi de la commande (en préparation, prête) ; rapports dédiés.

Pour : restaurants, cafés, terrasses.

Captures : `apixorder-commandes-recues.png`, `apixorder-carte-client.png`.

## ApixGo : à emporter et livraison

- Commandes à emporter et en livraison, heure souhaitée, téléphone et adresse.
- Zones de livraison avec frais, livreurs et argent à récupérer.
- Tableau de suivi : en préparation, prêtes, en livraison, remises.
- Commande en ligne par le client, plateformes de livraison (commission dans les rapports).

Pour : restaurants, snacks, pizzerias, dark kitchens.

Captures : `apixgo-emporter-livraison.png`, `apixgo-commande-en-ligne.png`.

## ApixClub : fidélité

Le club de fidélité de l'établissement.

- Points gagnés sur chaque ticket, bonus (jour, famille, produit, premier ticket), plafond et expiration.
- Cadeaux contre des points, posés à la caisse comme une remise ; offres (bienvenue, anniversaire, « on vous attend »).
- Page en ligne du membre, inscription en ligne, QR sur le ticket, carte imprimée à scanner.
- Niveaux (Bronze, Argent, Or…), parrainage, relances par e-mail avec accord, listes de membres, alertes.

Pour : restaurants, cafés, commerces.

(Pas de capture dans ce lot.)

## En préparation

- **ApixFin** (pont vers le comptable) : le module existe dans la licence et son code est en cours de construction
  (plan comptable par pays, correspondances, écritures). À ne pas présenter comme disponible pour l'instant.
- **ApixTap** (paiement par carte en ligne) : annoncé, pas encore de code.
