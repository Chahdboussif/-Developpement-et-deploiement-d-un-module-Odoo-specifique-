# ScentLab — module Odoo 19

Gestion des parfums, des séances de test et des évaluations olfactives.

## Fonctionnalités
- Parfums : référence unique, famille olfactive, workflow (Brouillon → En test → Validé / À améliorer / Rejeté), article Odoo lié
- Séances : rattachées à un parfum (Brouillon → En cours → Terminé)
- Évaluations : 3 notes de 1 à 5, moyenne et décision calculées (≥ 4 Validé ; ≥ 3 À améliorer ; sinon Rejeté)
- Rapport PDF d'évaluation

## Prérequis
- Odoo 19 Community et PostgreSQL
- wkhtmltopdf 0.12.6 (version « with patched qt ») pour le PDF
- Modules standard : `base`, `product`

## Installation
1. Cloner ce dépôt.
2. Ajouter le dossier qui contient `scent_lab` à `addons_path` dans `odoo.conf`.
3. Redémarrer Odoo, activer le mode développeur, puis Applications > Mettre à jour la liste.
4. Rechercher « ScentLab » et installer.

En ligne de commande : `python odoo-bin -c odoo.conf -d ma_base -i scent_lab`

## Configuration
Paramètres > Utilisateurs : choisir le rôle ScentLab.

| Rôle | Lire / créer / modifier | Supprimer | Décider sur un parfum |
|---|---|---|---|
| Utilisateur | oui | non | non |
| Responsable | oui | oui | oui |

L'administrateur est Responsable par défaut.

## Utilisation
1. ScentLab > Parfums : créer un parfum, puis « Lancer les tests ».
2. ScentLab > Séances : créer une séance pour ce parfum, puis « Démarrer ».
3. ScentLab > Évaluations : saisir les notes.
4. Ouvrir une évaluation > menu d'actions (roue dentée) > Imprimer > Rapport d'évaluation.

## Tests
`python odoo-bin -c odoo.conf -d base_test -i scent_lab --test-enable --test-tags /scent_lab --stop-after-init`
