---
id: CICD-003
titre: "GitHub Actions : « Resource not accessible by integration » (permissions du GITHUB_TOKEN)"
categorie: "CI/CD > GitHub Actions"
niveau: N3
faq: false
mots_cles: [GITHUB_TOKEN, Resource not accessible by integration, permissions workflow, 403, contents write, packages write, id-token]
systemes: [GitHub Actions]
references: ["Documentation GitHub : permissions for the GITHUB_TOKEN"]
maj: 2026-12
---

## Symptômes

Une étape qui publie une release, pousse une image sur GHCR, commente une PR ou pousse un commit échoue avec `403` / `Resource not accessible by integration`.

## Diagnostic

Le `GITHUB_TOKEN` n'a que les droits accordés par le bloc `permissions` du workflow (ou du job). Si le bloc est absent, c'est la valeur par défaut du dépôt/de l'organisation qui s'applique (souvent lecture seule).

## Résolution

Déclarer explicitement le minimum nécessaire, au niveau du job de préférence :

```yaml
permissions:
  contents: write        # créer une release, pousser un tag
  packages: write        # publier sur ghcr.io
  pull-requests: write   # commenter une PR
  id-token: write        # fédération OIDC vers le cloud
```

- Déclarer `permissions` ailleurs remet à `none` toutes les permissions non listées : penser à `contents: read` pour le checkout.
- Sur les PR de forks, le jeton reste en lecture seule quoi qu'on déclare.
- Pour agir sur **un autre dépôt**, le `GITHUB_TOKEN` ne suffit pas : utiliser une GitHub App (jeton à durée courte) plutôt qu'un jeton personnel.

## Vérification

L'étape réussit avec les permissions déclarées.

## Escalader si

Besoin de droits d'administration sur l'organisation depuis la CI : revue de sécurité.
