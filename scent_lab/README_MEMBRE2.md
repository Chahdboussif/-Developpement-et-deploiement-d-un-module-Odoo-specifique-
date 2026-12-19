# Membre 2 — Gestion des séances (Odoo 19)

Le modèle `scent.session` est relié au modèle du membre 1, `scent.perfume`, par `perfume_id` (Many2one). Une séance contient un nom, un parfum, une date, un responsable et un état.

Workflow : Brouillon → En cours → Terminé. Une remise en brouillon est possible. Les méthodes vérifient l'état avant de démarrer ou de terminer.

## Installation et test manuel
1. Placer le dossier complet `scent_lab` dans un chemin d'addons déclaré dans la configuration locale Odoo.
2. Redémarrer Odoo, activer le mode développeur et actualiser la liste des applications. Installer ScentLab (ou mettre à niveau s'il est déjà installé).
3. Aller dans ScentLab > Séances. Créer une séance, choisir un parfum, enregistrer et tester les boutons Démarrer, Terminer, Remettre en brouillon.
4. Vérifier la liste, les filtres et les deux séances d'exemple. Capturer le formulaire et la liste pour le rapport.
5. Les tests Python de `tests/test_scent_session.py` vérifient les valeurs par défaut, la relation et les transitions; les exécuter sur une base de test avec le mode tests Odoo.

Le membre 3 peut relier les évaluations via un Many2one vers `scent.session`. Les droits actuels sont provisoires pour les utilisateurs internes, à affiner avec le membre 4. Aucun changement au modèle des parfums.
