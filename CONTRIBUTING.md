# Contribuer

Merci ! L'objectif est une base **énorme, fiable et directement utilisable** par les techniciens N1 comme par les ingénieurs système, réseau, cloud, DevOps et sécurité.

## Ce qui fait une bonne fiche

1. **Un problème concret par fiche**, avec un titre qui ressemble à ce que tape un technicien dans la recherche (idéalement le message d'erreur).
2. **Les messages d'erreur exacts** dans *Symptômes* et dans `mots_cles` : c'est ce que la recherche GLPI et la recherche sémantique de l'IA font correspondre.
3. **Des commandes testées**, avec la version des systèmes dans `systemes`.
4. **Le diagnostic avant la solution** : on vérifie, puis on corrige.
5. **Une section « Escalader si »** : quand passer au niveau supérieur et quoi joindre au ticket.
6. **Pas de copier-coller de documentation** : rédigez avec vos mots, en français, et citez les sources dans `references`. Le contenu du dépôt est sous licence CC BY-SA 4.0 ; n'y intégrez pas de texte sous une licence incompatible.
7. **Aucune donnée interne** : pas de noms de serveurs réels, d'adresses IP publiques, de mots de passe ou d'informations sur votre entreprise.
8. **Sécurité d'abord** : jamais de `chmod 777`, de désactivation de SELinux, de TLS ou de vérification de signature comme « solution ».

## Créer une fiche

```bash
pip install -r requirements.txt
python tools/kb.py new LIN "Le serveur ne répond plus en SSH après une mise à jour"
# → crée kb/08-linux/LIN-031-….md à partir du modèle
```

Préfixes disponibles : `UTIL POSTE MSO IMP ADS ENTRA NET FW LIN DEB WEB BDD VIRT DOCK K8S CICD IAC SEC SUP AZ AWS GCP MW GLPI`.

Puis complétez la fiche en suivant le modèle (`templates/fiche.md`) :

```yaml
---
id: LIN-031
titre: "Titre clair"
categorie: "Linux > Sous-catégorie"
niveau: N2            # N1 support utilisateurs, N2 administration, N3 expertise
faq: false            # true = rédigée pour les utilisateurs, publiée dans la FAQ
mots_cles: [message d'erreur exact, terme, terme]
systemes: [Debian 13, Ubuntu 24.04]
references: ["man sshd_config", https://lien-vers-la-doc-officielle]
maj: 2026-12
---
```

Sections obligatoires : `## Symptômes`, `## Diagnostic`, `## Résolution`, `## Vérification`. Recommandées : `## Causes probables`, `## Escalader si`.

Pour renvoyer vers une autre fiche, écrivez simplement son identifiant (ex. « voir UTIL-002 ») : le lint vérifie que la fiche existe.

## Vérifier avant d'envoyer

```bash
python tools/kb.py lint      # métadonnées, sections, doublons, renvois
python tools/kb.py build     # génère les exports
python -m unittest discover -s tests   # rendus (dont XHTML Confluence) et connecteurs ITSM simulés
```

La CI exécute les mêmes vérifications sur chaque pull request.

## Ajouter un connecteur ITSM

Créez `tools/connecteurs/<outil>.py` : une classe dérivée de `Connecteur` (voir `base.py`) avec ses `variables` d'environnement et quatre méthodes (`preparer_categories`, `articles_existants`, `creer`, `mettre_a_jour`), déclarez-la dans `connecteurs/__init__.py`, puis ajoutez un faux serveur dans `tests/faux_serveurs.py` et un test d'idempotence (deux imports successifs = aucun doublon). Indiquez dans la PR sur quelle version réelle de l'outil vous l'avez essayé.

## Proposer sans coder

Ouvrez une issue avec le modèle **« Nouvelle fiche »** (problème rencontré, symptômes, solution qui a fonctionné) ou **« Correction »** (fiche concernée, ce qui est faux ou obsolète). Consultez aussi la [feuille de route](ROADMAP.md) : chaque ligne non cochée attend son auteur.
