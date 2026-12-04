---
id: DOCK-012
titre: "Mettre à jour un conteneur sans perdre ses données"
categorie: "Conteneurs (Docker / Podman) > Docker"
niveau: N2
faq: false
mots_cles: [mise à jour conteneur, volume, docker compose pull, données perdues, tag latest, sauvegarde volume]
systemes: [Docker, Docker Compose v2]
references: ["https://docs.docker.com/engine/storage/volumes/"]
maj: 2026-12
---

## Symptômes

Après la mise à jour d'un conteneur (nouvelle image), l'application repart de zéro : configuration et données ont disparu.

## Diagnostic

Un conteneur est **jetable** : tout ce qui est écrit hors d'un **volume** ou d'un montage disparaît quand il est recréé. Vérifier les montages :

```bash
docker inspect app --format '{{json .Mounts}}'
```

## Résolution

1. Déclarer les dossiers de données de l'application en volumes (voir la documentation de l'image : `/var/lib/postgresql/data`, `/data`, etc.) :

```yaml
services:
  app:
    image: registry.entreprise.local/app:1.4.2
    volumes:
      - app-data:/data
volumes:
  app-data:
```

2. Avant la mise à jour : sauvegarder le volume (ou la base avec son outil natif, BDD-004, BDD-009), et lire les notes de version de l'image (migrations).
3. Utiliser une **version précise** plutôt que `latest`, pour maîtriser quand la version change.
4. Mettre à jour :

```bash
docker compose pull
docker compose up -d
docker image prune -f
```

## Vérification

Après la mise à jour, l'application conserve sa configuration et ses données, et affiche la nouvelle version.

## Escalader si

Données déjà perdues (pas de volume) : elles ne sont récupérables que depuis une sauvegarde ou depuis l'ancien conteneur s'il n'a pas été supprimé (`docker cp`).
