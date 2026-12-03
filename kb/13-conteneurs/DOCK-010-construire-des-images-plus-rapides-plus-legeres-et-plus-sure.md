---
id: DOCK-010
titre: "Construire des images plus rapides, plus légères et plus sûres"
categorie: "Conteneurs (Docker / Podman) > Images"
niveau: N3
faq: false
mots_cles: [Dockerfile, build lent, cache de build, multi-stage, .dockerignore, image légère, BuildKit, utilisateur non root]
systemes: [Docker BuildKit, Buildah]
references: ["Documentation Dockerfile", "docker buildx"]
maj: 2026-12
---

## Symptômes

Les builds prennent plusieurs minutes même pour une petite modification ; images de plus de 1 Go ; scanners de vulnérabilités qui remontent des centaines d'alertes.

## Diagnostic

```bash
docker history image:tag --no-trunc | head -20     # poids de chaque couche
docker buildx build --progress=plain .             # étapes qui ne profitent pas du cache
```

## Résolution

1. **Ordre des instructions** : copier d'abord les fichiers de dépendances, installer, puis copier le code (le cache n'est invalidé qu'à partir de l'étape qui change) :

```dockerfile
FROM node:22-slim AS build
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM node:22-slim
WORKDIR /app
COPY --from=build /app/dist ./dist
COPY --from=build /app/node_modules ./node_modules
USER node
CMD ["node", "dist/server.js"]
```

2. **Build multi-étapes** : les outils de compilation ne vont pas dans l'image finale.
3. `.dockerignore` : exclure `.git`, `node_modules`, fichiers de tests, secrets.
4. Images de base minimales (`-slim`, distroless, Alpine si compatible), versions figées.
5. Exécuter en utilisateur **non root** (`USER`).
6. Cache partagé en CI : `docker buildx build --cache-from type=registry,ref=… --cache-to type=registry,ref=…,mode=max` (CICD-007).
7. Scanner l'image (Trivy, Grype) dans le pipeline.

## Vérification

Build incrémental en quelques secondes ; image finale nettement plus légère ; moins de vulnérabilités remontées.

## Escalader si

Exigences de conformité (images signées, SBOM) : mettre en place la signature (cosign) et la génération de SBOM dans la CI.
