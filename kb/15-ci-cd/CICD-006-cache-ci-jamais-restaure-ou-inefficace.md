---
id: CICD-006
titre: "Cache CI jamais restauré ou inefficace"
categorie: "CI/CD > Performances"
niveau: N3
faq: false
mots_cles: [cache CI, actions/cache, cache key, GitLab cache, dépendances, npm ci, pip cache, cache miss]
systemes: [GitHub Actions, GitLab CI]
references: ["actions/cache", "Documentation GitLab : caching"]
maj: 2026-12
---

## Symptômes

Chaque pipeline retélécharge toutes les dépendances (« Cache not found for input keys ») ; temps de build élevés.

## Diagnostic

1. La **clé** du cache change-t-elle à chaque exécution (contient un SHA de commit, une date) ?
2. Le chemin mis en cache est-il le bon (`~/.npm` et non `node_modules` avec `npm ci`, qui le supprime) ?
3. GitLab : runners différents sans cache partagé (S3/GCS) → chaque runner a son propre cache local.

## Résolution

**GitHub Actions** — clé basée sur le fichier de verrouillage, avec repli :

```yaml
- uses: actions/cache@v4
  with:
    path: ~/.npm
    key: npm-${{ runner.os }}-${{ hashFiles('**/package-lock.json') }}
    restore-keys: npm-${{ runner.os }}-
```

(Les actions `setup-node`, `setup-python`, `setup-java` ont une option `cache:` intégrée.)

**GitLab CI** :

```yaml
cache:
  key:
    files: [package-lock.json]
  paths: [.npm/]
  policy: pull-push
variables:
  npm_config_cache: "$CI_PROJECT_DIR/.npm"
```

- Configurer un cache distribué (S3/MinIO) pour les runners autoscalés.
- Jobs qui lisent seulement : `policy: pull` (évite de réécrire le cache).

## Vérification

Journal du job : « Cache restored from key… » et durée de l'étape d'installation fortement réduite.

## Escalader si

Cache volumineux qui ralentit plus qu'il n'accélère : mesurer et cibler uniquement les dépendances.
