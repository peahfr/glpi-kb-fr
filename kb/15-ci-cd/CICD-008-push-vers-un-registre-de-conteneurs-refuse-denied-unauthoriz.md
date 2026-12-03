---
id: CICD-008
titre: "Push vers un registre de conteneurs refusé (denied / unauthorized)"
categorie: "CI/CD > Images de conteneurs"
niveau: N3
faq: false
mots_cles: [denied requested access to the resource is denied, unauthorized authentication required, docker push, ACR, ECR, GHCR, Harbor]
systemes: [Docker, GHCR, GitLab Registry, Azure Container Registry, Amazon ECR, Harbor]
references: ["docker login"]
maj: 2026-12
---

## Symptômes

`denied: requested access to the resource is denied` ou `unauthorized: authentication required` lors du `docker push`.

## Diagnostic

1. L'image est-elle **étiquetée** avec le nom complet du registre (`registre.exemple.com/projet/image:tag`) ? Sans préfixe, Docker pousse vers Docker Hub.
2. Le `docker login` a-t-il été fait sur ce registre précis, et le jeton a-t-il le droit d'écriture ?
3. Le projet/dépôt existe-t-il dans le registre (Harbor, ECR exigent souvent sa création préalable) ?

## Résolution

| Registre | Authentification en CI |
|---|---|
| GHCR | `GITHUB_TOKEN` avec `permissions: packages: write` (CICD-003) |
| GitLab | `$CI_REGISTRY_USER` / `$CI_REGISTRY_PASSWORD` (jeton du job) |
| Azure ACR | identité fédérée OIDC + rôle **AcrPush** ; `az acr login -n monacr` |
| Amazon ECR | rôle OIDC + `aws ecr get-login-password \| docker login --username AWS --password-stdin <compte>.dkr.ecr.<region>.amazonaws.com` ; créer le dépôt ECR |
| Harbor | compte robot avec droit *push* sur le projet |

- Retaguer correctement : `docker tag image:tag registre/projet/image:tag`.
- Vérifier l'expiration du jeton (ECR : 12 heures).

## Vérification

`docker push` se termine et l'image est visible dans le registre.

## Escalader si

Règles d'immuabilité des tags (tag déjà existant refusé) : utiliser un nouveau tag plutôt que désactiver la règle.
