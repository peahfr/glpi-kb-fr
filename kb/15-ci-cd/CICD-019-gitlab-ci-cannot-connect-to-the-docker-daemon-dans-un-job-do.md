---
id: CICD-019
titre: "GitLab CI : « Cannot connect to the Docker daemon » dans un job Docker-in-Docker"
categorie: "CI/CD > GitLab CI"
niveau: N2
faq: false
mots_cles: [GitLab CI, Docker-in-Docker, dind, Cannot connect to the Docker daemon, DOCKER_HOST, privileged, DOCKER_TLS_CERTDIR]
systemes: [GitLab Runner, Docker]
references: ["https://docs.gitlab.com/ci/docker/using_docker_build/"]
maj: 2026-12
---

## Symptômes

Un job qui construit une image échoue avec « Cannot connect to the Docker daemon at tcp://docker:2375. Is the docker daemon running? ».

## Diagnostic

1. Le job déclare-t-il le service `docker:dind` ?
2. Le runner (exécuteur Docker) est-il en mode **privileged** (`privileged = true` dans `config.toml`) ? C'est obligatoire pour Docker-in-Docker.
3. Les variables TLS sont-elles cohérentes entre le client et le service ?

## Résolution

Configuration recommandée avec TLS :

```yaml
build:
  image: docker:27
  services:
    - docker:27-dind
  variables:
    DOCKER_HOST: tcp://docker:2376
    DOCKER_TLS_CERTDIR: "/certs"
    DOCKER_TLS_VERIFY: 1
    DOCKER_CERT_PATH: "/certs/client"
  script:
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA .
```

Côté runner, dans `config.toml` : `privileged = true` et `volumes = ["/certs/client", "/cache"]`.

Alternatives sans mode privilégié : Kaniko ou Buildah (CICD-007).

## Vérification

`docker info` s'exécute dans le job et la construction aboutit.

## Escalader si

Runner partagé entre plusieurs équipes : le mode privilégié donne beaucoup de pouvoir au job, préférer un runner dédié ou une construction sans démon.
