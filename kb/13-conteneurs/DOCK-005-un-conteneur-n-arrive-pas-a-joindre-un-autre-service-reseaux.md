---
id: DOCK-005
titre: "Un conteneur n'arrive pas à joindre un autre service (réseaux Docker / Compose)"
categorie: "Conteneurs (Docker / Podman) > Réseau"
niveau: N3
faq: false
mots_cles: [réseau Docker, docker compose network, connection refused conteneur, localhost conteneur, nom de service, host.docker.internal]
systemes: [Docker Engine, Docker Compose]
references: ["docker network inspect"]
maj: 2026-12
---

## Symptômes

L'application ne joint pas sa base de données : `connection refused` sur `localhost:5432`, ou `could not translate host name "db"`.

## Diagnostic

```bash
docker network ls
docker network inspect <reseau> --format '{{range .Containers}}{{.Name}} {{end}}'
docker exec appli getent hosts db         # résolution du nom du service
docker exec appli nc -vz db 5432          # si nc est présent dans l'image
```

## Causes probables

- **`localhost` dans un conteneur désigne le conteneur lui-même**, pas l'hôte ni les autres conteneurs.
- Les deux conteneurs ne sont pas sur le même réseau (piles Compose différentes, réseau `bridge` par défaut sans résolution de noms).
- Le service cible écoute sur `127.0.0.1` à l'intérieur de son conteneur au lieu de `0.0.0.0`.
- Le service cible n'est pas encore prêt au moment de la connexion.

## Résolution

1. Utiliser le **nom du service Compose** comme hôte (`DB_HOST=db`), sur un réseau commun.
2. Relier deux piles Compose avec un réseau externe partagé :

```yaml
networks:
  partage:
    external: true      # créé une fois : docker network create partage
```

3. Joindre un service de l'hôte : `host.docker.internal` (ajouter `extra_hosts: ["host.docker.internal:host-gateway"]` sous Linux).
4. Configurer le service cible pour écouter sur `0.0.0.0`.
5. `depends_on` + `healthcheck` pour l'ordre de démarrage.

## Vérification

`docker exec appli nc -vz db 5432` réussit et l'application se connecte.

## Escalader si

Conflit entre le réseau Docker (172.17.0.0/16 par défaut) et un réseau de l'entreprise : changer `default-address-pools` dans `daemon.json`.
