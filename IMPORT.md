# Importer la base dans GLPI

Deux méthodes : le **script API** (recommandé : catégories, ciblage et mises à jour automatiques) ou le **plugin Data Injection** (import manuel de fichiers CSV).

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
