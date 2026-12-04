---
id: DOCK-011
titre: "Docker Compose : variables .env non prises en compte"
categorie: "Conteneurs (Docker / Podman) > Docker Compose"
niveau: N2
faq: false
mots_cles: [Docker Compose, .env, env_file, variables d'environnement, interpolation, docker compose config]
systemes: [Docker Compose v2]
references: ["https://docs.docker.com/compose/how-tos/environment-variables/"]
maj: 2026-12
---

## Symptômes

Un service démarre avec des valeurs vides ou par défaut, alors que les variables sont définies dans un fichier `.env`.

## Diagnostic

Deux mécanismes distincts, souvent confondus :
- le fichier **`.env`** à côté du `compose.yaml` sert à **remplacer les `${VARIABLES}` dans le fichier Compose** lui-même ; il n'est pas transmis automatiquement aux conteneurs ;
- **`env_file:`** ou **`environment:`** dans un service définissent les variables **à l'intérieur** du conteneur.

Afficher la configuration finale, variables résolues :

```bash
docker compose config
```

## Résolution

1. Pour transmettre les variables au conteneur :

```yaml
services:
  app:
    image: registry.entreprise.local/app:1.4.2
    env_file: .env
    environment:
      DB_HOST: ${DB_HOST:-db}
```

2. Lancer `docker compose` depuis le dossier du projet (ou utiliser `--project-directory` / `--env-file`).
3. Recréer le conteneur après une modification : `docker compose up -d --force-recreate app` (un simple redémarrage ne relit pas les variables).
4. Ne pas versionner le `.env` s'il contient des secrets (l'ajouter au `.gitignore`).

## Vérification

`docker compose exec app env | grep DB_` affiche les bonnes valeurs.

## Escalader si

Secrets sensibles : préférer les secrets Compose ou un coffre plutôt que des variables d'environnement.
