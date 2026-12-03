---
id: CICD-007
titre: "Construire des images Docker en CI (docker-in-docker, buildx, Kaniko)"
categorie: "CI/CD > Images de conteneurs"
niveau: N3
faq: false
mots_cles: [docker build CI, docker-in-docker, dind, buildx, Kaniko, Cannot connect to the Docker daemon CI, cache registre]
systemes: [GitHub Actions, GitLab CI, Kubernetes runners]
references: ["docker/build-push-action", "Documentation GitLab : Docker-in-Docker"]
maj: 2026-12
---

## Symptômes

`Cannot connect to the Docker daemon at tcp://docker:2375` dans un job GitLab ; builds très lents faute de cache ; interdiction des conteneurs privilégiés sur le cluster.

## Diagnostic

Quel runner/exécuteur ? (machine virtuelle GitHub, exécuteur Docker ou Kubernetes GitLab) — et les conteneurs **privilégiés** sont-ils autorisés ?

## Résolution

**GitHub Actions** (runner hébergé, Docker disponible) :

```yaml
- uses: docker/setup-buildx-action@v3
- uses: docker/login-action@v3
  with: { registry: ghcr.io, username: ${{ github.actor }}, password: ${{ secrets.GITHUB_TOKEN }} }
- uses: docker/build-push-action@v6
  with:
    push: true
    tags: ghcr.io/${{ github.repository }}:${{ github.sha }}
    cache-from: type=gha
    cache-to: type=gha,mode=max
```

**GitLab CI avec docker-in-docker** (runner en mode privilégié) :

```yaml
build:
  image: docker:27
  services: [docker:27-dind]
  variables:
    DOCKER_TLS_CERTDIR: "/certs"
  script:
    - docker login -u "$CI_REGISTRY_USER" -p "$CI_REGISTRY_PASSWORD" "$CI_REGISTRY"
    - docker build --cache-from "$CI_REGISTRY_IMAGE:latest" -t "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA" .
    - docker push "$CI_REGISTRY_IMAGE:$CI_COMMIT_SHA"
```

**Sans privilèges** (Kubernetes durci) : outils de build sans démon (BuildKit rootless, Buildah) ou Kaniko selon ce qui est maintenu et validé dans votre environnement.

Étiqueter avec le SHA du commit (traçabilité) plutôt qu'avec `latest` seul.

## Vérification

Image poussée dans le registre, build incrémental rapide grâce au cache.

## Escalader si

Politique de sécurité qui interdit dind : valider l'outil de build sans privilèges avec l'équipe plateforme.
