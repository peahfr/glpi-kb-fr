---
id: GLPI-002
titre: "Importer la base de connaissances glpi-kb-fr dans GLPI"
categorie: "GLPI > Base de connaissances"
niveau: N2
faq: false
mots_cles: [import base de connaissances, glpi-kb-fr, Data Injection, API GLPI, KnowbaseItem, catégories, ciblage, articles non publiés]
systemes: [GLPI 10/11/12]
references: ["https://github.com/peahfr/glpi-kb-fr", "Plugin Data Injection"]
maj: 2026-12
---

## Symptômes

Vous voulez démarrer avec une base de connaissances fournie (fiches N1 à N3) plutôt qu'une base vide, et la mettre à jour régulièrement.

## Diagnostic

Deux méthodes, détaillées dans le fichier `IMPORT.md` du dépôt :
- **Script API** (`tools/kb.py push`) : crée les catégories, les articles, leur catégorie et leur **ciblage** ; peut être relancé pour mettre à jour (rapprochement par titre).
- **Plugin Data Injection** : import manuel des fichiers CSV `dist/categories.csv` puis `dist/glpi-kb-fr.csv`.

## Résolution

**Méthode API (recommandée)** :
1. GLPI : *Configuration > Générale > API* : activer l'API REST, créer un client API (filtré par IP) et noter l'**App-Token** ; dans les préférences d'un compte de service dédié (droits sur la base de connaissances), générer un **jeton d'API**.
2. Sur un poste avec Python :

```bash
git clone https://github.com/peahfr/glpi-kb-fr && cd glpi-kb-fr
pip install -r requirements.txt
export GLPI_URL=https://glpi.entreprise.local GLPI_APP_TOKEN=… GLPI_USER_TOKEN=…
python tools/kb.py push --dry-run          # simulation
python tools/kb.py push                    # import réel (toute la base)
python tools/kb.py push --domaine LIN DEB  # ou seulement certains domaines
```

**Ciblage** : un article sans cible reste visible uniquement par son auteur et marqué « non publié ». Le script cible l'entité racine en récursif (`--entite` pour en choisir une autre) ; à ajuster ensuite par profil ou groupe si les fiches N3 ne doivent être visibles que des techniciens concernés.

**FAQ** : les fiches marquées `faq: true` sont rédigées pour les utilisateurs et publiées dans la FAQ.

## Vérification

*Outils > Base de connaissances* : les catégories apparaissent et une recherche (ex. « compte verrouillé ») renvoie la fiche UTIL-001.

## Escalader si

Fiches à adapter à votre contexte (noms de serveurs, procédures internes) : les modifier dans GLPI ou, mieux, contribuer les améliorations génériques au dépôt.
