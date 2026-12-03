---
id: DOCK-004
titre: "Permission denied sur un volume monté dans un conteneur"
categorie: "Conteneurs (Docker / Podman) > Stockage"
niveau: N3
faq: false
mots_cles: [permission denied volume, UID GID, bind mount, chown, rootless, user namespace, "option :Z SELinux"]
systemes: [Docker Engine, Podman]
references: ["docker run --user", "Documentation des bind mounts"]
maj: 2026-12
---

## Symptômes

L'application dans le conteneur ne peut pas écrire dans un répertoire monté depuis l'hôte (`Permission denied`, `EACCES`).

## Diagnostic

```bash
docker exec appli id                         # UID/GID du processus dans le conteneur
ls -ln /srv/appli/data                       # propriétaire numérique côté hôte
docker inspect appli --format '{{json .Mounts}}'
```

Les droits sont vérifiés sur les **UID/GID numériques** : un utilisateur `node` (UID 1000) dans le conteneur ne peut pas écrire dans un répertoire appartenant à root (UID 0) sur l'hôte.

## Résolution

1. Donner le répertoire hôte à l'UID utilisé par le conteneur : `chown -R 1000:1000 /srv/appli/data`.
2. Ou lancer le conteneur avec l'UID de l'hôte : `user: "1000:1000"` dans Compose (si l'image le permet).
3. Utiliser un **volume nommé** Docker plutôt qu'un bind mount (Docker initialise ses droits depuis l'image).
4. SELinux (RHEL, Podman) : ajouter `:Z` (privé) ou `:z` (partagé) au montage : `-v /srv/data:/data:Z`.
5. Podman rootless / user namespaces : l'UID du conteneur est décalé sur l'hôte ; utiliser `podman unshare chown` pour corriger.

Éviter de lancer le conteneur en root uniquement pour contourner le problème.

## Vérification

`docker exec appli touch /data/test` réussit.

## Escalader si

Image qui impose un UID incompatible avec le stockage partagé (NFS) : voir avec l'éditeur ou reconstruire l'image.
