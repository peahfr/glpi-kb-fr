# Importer la base dans GLPI (et dans les autres outils ITSM)

> **Pas sur GLPI ?** Jira Service Management (Confluence), ServiceNow, Zendesk, Freshservice et iTop sont pris en charge par le même script : voir [Autres outils ITSM](#autres-outils-itsm) plus bas.

Pour GLPI, deux méthodes : le **script API** (recommandé : catégories, ciblage et mises à jour automatiques) ou le **plugin Data Injection** (import manuel de fichiers CSV).

> Testez d'abord sur une instance de recette. Les fiches arrivent dans une arborescence de catégories dédiée, sans toucher à vos articles existants.

---

## Méthode 1 — Script API (recommandée)

### 1. Préparer GLPI

1. **Configuration > Générale > API** :
   - activer l'API REST ;
   - activer la connexion avec un jeton externe ;
   - créer un **client API** limité à l'IP du poste qui lancera l'import, et noter son **App-Token**.
2. Créer un **compte de service** (ex. `svc-kb-import`) avec un profil qui a les droits de création et de modification sur la base de connaissances et ses catégories.
3. Dans les préférences de ce compte, onglet *Clés d'accès distant*, générer le **jeton d'API**.

### 2. Lancer l'import

```bash
git clone https://github.com/peahfr/glpi-kb-fr && cd glpi-kb-fr
python3 -m venv .venv && . .venv/bin/activate
pip install -r requirements.txt

export GLPI_URL="https://glpi.entreprise.local"
export GLPI_APP_TOKEN="…"
export GLPI_USER_TOKEN="…"

python tools/kb.py push --dry-run            # simulation : affiche ce qui serait créé
python tools/kb.py push                      # import complet
python tools/kb.py push --domaine LIN DEB    # ou seulement certains domaines
```

Options utiles :

| Option | Effet |
|---|---|
| `--dry-run` | simulation, aucune écriture |
| `--domaine UTIL POSTE …` | limite l'import à certains préfixes |
| `--entite 0` | entité cible du ciblage (0 = racine, récursif par défaut) |
| `--prefixe-niveau` | titres préfixés par `[N1]`, `[N2]`, `[N3]` |
| `--insecure` | ne vérifie pas le certificat TLS (lab uniquement) |

### 3. Ce que fait le script

- crée les **catégories** manquantes (arborescence complète) ;
- crée chaque **article** (contenu HTML, case FAQ) et l'associe à sa catégorie ;
- **cible** l'article sur l'entité choisie (sans cible, un article reste « non publié » et visible uniquement par son auteur) ;
- **met à jour** les articles existants (rapprochement par titre exact) lors des exécutions suivantes.

Relancez simplement `push` après un `git pull` pour récupérer les nouvelles fiches et corrections.

### 4. Après l'import

- Ajustez le ciblage si besoin (ex. fiches N3 visibles seulement des groupes techniques).
- Activez l'indexation sémantique de GLPI AI si vous l'utilisez, pour que les fiches servent de contexte au chat et aux suggestions (voir la fiche GLPI-001).

---

## Méthode 2 — Plugin Data Injection (sans script)

1. Installer le plugin **Data Injection** depuis le marketplace.
2. Générer les fichiers (ou les télécharger depuis la dernière *release* du dépôt) :

   ```bash
   python tools/kb.py build
   ```

   → `dist/categories.csv` et `dist/glpi-kb-fr.csv` (séparateur `;`, encodage UTF-8, guillemets doubles).
3. **Importer d'abord les catégories** : créer un modèle *Catégories de base de connaissances* (colonnes `nom`, `parent`), puis importer `categories.csv`. Les lignes sont triées pour que chaque parent soit créé avant ses enfants.
4. **Importer ensuite les articles** : modèle *Base de connaissances*, avec la correspondance :

   | Colonne CSV | Champ GLPI |
   |---|---|
   | `titre` | Sujet |
   | `contenu_html` | Contenu |
   | `categorie` | Catégorie (chemin complet) |
   | `faq` | Dans la FAQ |

5. Cibler les articles (sélection multiple > action *Ajouter une cible*), sinon ils restent non publiés.

La correspondance exacte des champs proposés par le plugin peut varier selon les versions de GLPI et du plugin : faites un essai avec quelques lignes avant l'import complet.

---

## Autres usages des exports

- `dist/glpi-kb-fr.jsonl` : une fiche par ligne (Markdown + métadonnées), prêt à indexer dans un RAG hors GLPI (Open WebUI, AnythingLLM, n8n, LangChain…).
- `dist/html/` : une page HTML par fiche, pour consultation ou copier-coller.
- `dist/kb-generique.csv` : CSV universel (UTF-8 avec BOM, séparateur virgule) avec catégorie, sous-catégorie, résumé, HTML et Markdown : à mapper dans l'import CSV de n'importe quel outil.
- `dist/glpi-kb-fr-markdown.zip` : les fiches rangées en dossiers par catégorie, pour un wiki Markdown (Wiki.js, BookStack, Outline, MkDocs, GitLab/GitHub Wiki).
- `dist/glpi-kb-fr-html.zip` : site statique (index + une page par fiche) à poser sur un intranet.

---

## Autres outils ITSM

Le script `tools/kb.py push` sait écrire dans six outils. Le principe est identique partout :

1. il crée l'arborescence de catégories manquante (sans toucher à l'existant) ;
2. il crée les fiches absentes et **met à jour** celles qui existent déjà (rapprochement par titre exact) : relancer l'import après une mise à jour du dépôt ne crée pas de doublon ;
3. `--dry-run` affiche ce qui serait fait sans rien écrire, `--brouillon` crée les articles non publiés pour relecture, `--domaine LIN DEB` limite l'import à certains domaines, `--niveau N1 N2` à certains niveaux, et `--selection selection.json` aux fiches choisies dans le [sélecteur web](https://peahfr.github.io/glpi-kb-fr/).

```bash
pip install -r requirements.txt
export …                                          # variables de l'outil (tableaux ci-dessous)
python tools/kb.py push --cible <outil> --dry-run # simulation
python tools/kb.py push --cible <outil>           # import
```

| Outil | `--cible` | Où arrivent les fiches |
|---|---|---|
| GLPI | `glpi` (défaut) | Base de connaissances, catégories hiérarchiques |
| Jira Service Management | `confluence` | Espace Confluence lié au projet de service : une page racine, une page par catégorie, une page par fiche |
| ServiceNow | `servicenow` | Table `kb_knowledge` d'une base existante, catégories `kb_category` hiérarchiques |
| Zendesk | `zendesk` | Guide (Help Center) : une catégorie par domaine, une section par sous-catégorie |
| Freshservice | `freshservice` | Solutions : une catégorie par domaine, un dossier par sous-catégorie |
| iTop | `itop` | Module FAQ (`FAQ` / `FAQCategory`) |

> **Honnêteté sur les tests.** Chaque connecteur est testé automatiquement (`python -m unittest discover -s tests`) contre une simulation des API documentées par l'éditeur : routes, pagination, champs obligatoires, idempotence. Ce n'est pas une instance réelle. Faites toujours un premier import sur une instance de recette ou un espace de test, avec `--dry-run` puis `--brouillon`, et ouvrez une issue si votre version se comporte différemment.

Après le premier import, renommer une fiche dans le dépôt crée un nouvel article (le rapprochement se fait par titre) : supprimez l'ancien à la main.

### Jira Service Management (Confluence)

Dans JSM, la base de connaissances **est** un espace Confluence lié au projet de service. Les fiches sont donc importées dans Confluence, puis l'espace est relié au projet.

1. Créez un espace Confluence dédié (ex. clé `KB`) — ou utilisez celui déjà lié à votre projet.
2. Créez un jeton : Cloud → [id.atlassian.com › Sécurité › Jetons d'API](https://id.atlassian.com/manage-profile/security/api-tokens) (jeton classique) ; Data Center → Profil › Jetons d'accès personnels.
3. Lancez l'import :

| Variable | Valeur |
|---|---|
| `CONFLUENCE_URL` | Cloud : `https://SITE.atlassian.net/wiki` — Data Center : `https://confluence.entreprise.local` |
| `CONFLUENCE_SPACE` | clé de l'espace, ex. `KB` |
| `CONFLUENCE_EMAIL` + `CONFLUENCE_TOKEN` | Cloud : adresse du compte et jeton d'API |
| `CONFLUENCE_PAT` | Data Center : jeton d'accès personnel (à la place des deux précédents) |
| `CONFLUENCE_PARENT_ID` | facultatif : page sous laquelle créer la racine (défaut : accueil de l'espace) |
| `CONFLUENCE_API` | facultatif : `v2` (Cloud) ou `v1` (Data Center) ; détecté automatiquement d'après l'URL |

```bash
python tools/kb.py push --cible confluence --dry-run
python tools/kb.py push --cible confluence
```

4. Dans JSM : **Paramètres du projet › Base de connaissances › Lier un espace** et choisissez l'espace. Les agents voient les fiches dans le panneau du ticket, et l'assistant (Atlassian Intelligence / Rovo) les utilise comme source.

Détails : les blocs de commandes deviennent des macros « Code » Confluence, chaque page reçoit les étiquettes `glpi-kb-fr`, le domaine (`lin`, `k8s`…), le niveau (`niveau-n2`) et `faq` le cas échéant. Les titres de page étant uniques dans un espace, les pages de catégories portent le chemin complet (« Linux › Réseau »).

### ServiceNow

Pré-requis : une base de connaissances existante (ex. « IT ») et un compte d'intégration ayant le droit d'écrire dans `kb_knowledge` et `kb_category` (rôle `knowledge_admin`, ou gestionnaire de cette base).

| Variable | Valeur |
|---|---|
| `SN_INSTANCE` | `https://entreprise.service-now.com` |
| `SN_USER` / `SN_PASSWORD` | compte d'intégration (authentification basique) |
| `SN_KB` | titre exact de la base (`IT`) ou son `sys_id` |

Les articles sont créés au format HTML, avec les mots-clés dans le champ `meta` (recherche). Par défaut ils sont écrits à l'état `published` : si votre base impose un workflow d'approbation, utilisez `--brouillon` pour les créer en `draft` et les faire passer par le circuit normal.

Sans API : `dist/kb-generique.csv` se charge par un **Import Set** avec une Transform Map vers `kb_knowledge` (`titre` → `short_description`, `contenu_html` → `text`, `mots_cles` → `meta`).

### Zendesk (Guide)

Pré-requis : accès API par jeton activé (Centre d'administration › Applications et intégrations › API Zendesk), un agent administrateur ou gestionnaire Guide, et la langue `fr` activée dans le centre d'aide.

| Variable | Valeur |
|---|---|
| `ZENDESK_URL` | `https://entreprise.zendesk.com` |
| `ZENDESK_EMAIL` / `ZENDESK_TOKEN` | adresse de l'agent et jeton d'API |
| `ZENDESK_LOCALE` | facultatif, défaut `fr` |
| `ZENDESK_PERMISSION_GROUP_ID` | facultatif : groupe de gestion (défaut : le premier) |
| `ZENDESK_USER_SEGMENT_ID` | facultatif : segment de lecteurs. **Sans valeur, les articles sont visibles par tous** : indiquez un segment « agents » pour une base interne |

Aucune notification n'est envoyée aux abonnés. Les étiquettes (`label_names`) reprennent domaine, niveau et `faq`.

### Freshservice

| Variable | Valeur |
|---|---|
| `FRESHSERVICE_URL` | `https://entreprise.freshservice.com` |
| `FRESHSERVICE_API_KEY` | clé d'API de l'agent (Profil › Clé d'API) |
| `FRESHSERVICE_VISIBILITE` | facultatif : 1 tout le monde, 2 utilisateurs connectés, **3 agents (défaut)** |

Chaque fiche devient un article permanent (publié, ou brouillon avec `--brouillon`), avec mots-clés et tags.

### iTop

Pré-requis : le module **FAQ** (`itop-faq-light`) installé, l'API REST accessible (`/webservices/rest.php`) et un compte ayant le profil **REST Services User** plus un profil autorisé à créer des FAQ.

| Variable | Valeur |
|---|---|
| `ITOP_URL` | `https://itop.entreprise.local` |
| `ITOP_TOKEN` | jeton d'application ou personnel (iTop 3.x, recommandé) |
| `ITOP_USER` / `ITOP_PASSWORD` | à défaut de jeton |
| `ITOP_API_VERSION` | facultatif, défaut `1.3` |

Les catégories FAQ d'iTop n'étant pas hiérarchiques, leur nom reprend le chemin complet (« Linux / Réseau »). Le résumé de la FAQ est tiré de la section Symptômes, les mots-clés vont dans `key_words`. iTop n'a pas d'état brouillon : `--brouillon` est sans effet.

### Autres outils (EasyVista, TOPdesk, Ivanti, BookStack, Wiki.js…)

Utilisez les exports de la [dernière release](https://github.com/peahfr/glpi-kb-fr/releases/latest) :

- `kb-generique.csv` dans l'assistant d'import CSV de l'outil ;
- `glpi-kb-fr-markdown.zip` pour un wiki Markdown ;
- `glpi-kb-fr.jsonl` pour un assistant IA / RAG.

Un connecteur pour votre outil vous manque ? Chacun tient dans un seul fichier d'une centaine de lignes (`tools/connecteurs/`) : les contributions sont bienvenues.

