---
id: DOCK-002
titre: "Docker : « no space left on device » (images, volumes, journaux)"
categorie: "Conteneurs (Docker / Podman) > Stockage"
niveau: N3
faq: false
mots_cles: [no space left on device, docker system df, docker system prune, /var/lib/docker, images inutilisées, build cache]
systemes: [Docker Engine]
references: ["docker system df", "docker system prune"]
maj: 2026-12
---

## Symptômes

Les builds ou les démarrages échouent avec `no space left on device` ; `/var/lib/docker` occupe la majorité du disque.

## Diagnostic

```bash
docker system df            # images, conteneurs, volumes, cache de build
docker system df -v | head -50
du -sh /var/lib/docker/containers/*/*-json.log | sort -h | tail   # journaux de conteneurs (voir DOCK-008)
```

## Résolution

1. Supprimer les éléments inutilisés (**lire ce qui sera supprimé avant de confirmer**) :

```bash
docker container prune                 # conteneurs arrêtés
docker image prune -a --filter "until=168h"   # images non utilisées depuis 7 jours
docker builder prune --filter "until=72h"     # cache de build
docker volume prune                    # ATTENTION : volumes non rattachés = données possiblement importantes
```

   `docker system prune -a` fait tout sauf les volumes ; ne jamais ajouter `--volumes` sans vérification.
2. Limiter la taille des journaux des conteneurs (DOCK-008).
3. Automatiser un nettoyage régulier (timer systemd) sur les machines de build/CI.
4. Déplacer la racine Docker sur un volume dédié (`"data-root": "/data/docker"` dans `/etc/docker/daemon.json`).

## Vérification

`docker system df` montre l'espace récupéré, `df -h` indique au moins 20 % libre.

## Escalader si

Un volume contient des données métier : ne pas le supprimer sans accord du propriétaire de l'application.
