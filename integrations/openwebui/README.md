# Intégration Open WebUI

`outil_glpi.py` est un **outil Open WebUI** qui permet à un assistant de lire un ticket GLPI (description, suivis, tâches, solution) par l'API REST v1 de GLPI, en lecture seule.

Procédure complète (vLLM, Open WebUI, base de connaissances, modèle « Assistant support ») : fiche [GLPI-015](../../kb/23-glpi/).

## Installation

1. GLPI : activer l'API REST (*Configuration › Générales › API*), créer un client API limité à l'IP du serveur Open WebUI, et un compte de service **en lecture seule** sur les tickets avec un jeton d'API.
2. Open WebUI : *Espace de travail › Outils › Créer*, coller le contenu de `outil_glpi.py`, enregistrer.
3. Renseigner les réglages (*Valves*) : URL de GLPI, App-Token, jeton utilisateur.
4. Activer l'outil sur le modèle utilisé par les techniciens.

## Sécurité

- Un outil Open WebUI exécute du code Python sur le serveur : relisez ce fichier avant de l'installer.
- Le compte GLPI ne doit pouvoir **que lire** les tickets des entités concernées.
- Les données des tickets transitent uniquement entre GLPI, Open WebUI et votre serveur vLLM.

Licence du code : MIT (voir `LICENSE-CODE` à la racine du dépôt).
