---
id: DOCK-003
titre: "Docker : « port is already allocated »"
categorie: "Conteneurs (Docker / Podman) > Réseau"
niveau: N3
faq: false
mots_cles: [port is already allocated, bind address already in use, docker port, publication de port, docker-proxy]
systemes: [Docker Engine, Docker Compose]
references: ["docker ps --format", "ss -tlnp"]
maj: 2026-12
---

## Symptômes

`Error response from daemon: driver failed programming external connectivity … Bind for 0.0.0.0:8080 failed: port is already allocated`.

## Diagnostic

```bash
docker ps --format '{{.Names}}\t{{.Ports}}' | grep 8080   # un autre conteneur publie déjà le port ?
ss -tlnp | grep ':8080 '                                  # ou un service de l'hôte
```

## Résolution

1. Arrêter l'ancien conteneur ou l'ancienne pile Compose qui occupe le port (`docker compose down` dans son répertoire).
2. Changer le port publié côté hôte : `ports: - "8081:8080"`.
3. Si un service de l'hôte occupe le port (nginx, Apache), décider lequel doit l'avoir (LIN-019).
4. Bonne pratique : publier uniquement sur l'interface nécessaire (`127.0.0.1:8080:8080` quand un reverse proxy local est devant), et passer par un reverse proxy unique (Traefik, nginx) pour les ports 80/443.

Rappel : les ports publiés par Docker **contournent ufw** (règles insérées dans la chaîne DOCKER) ; ne pas compter sur ufw pour les protéger.

## Vérification

Le conteneur démarre et `docker ps` affiche la publication attendue.

## Escalader si

Conflits fréquents sur un hôte partagé : définir une convention d'attribution des ports.
