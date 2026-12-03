---
id: DOCK-001
titre: "Conteneur Docker qui redémarre en boucle ou s'arrête aussitôt"
categorie: "Conteneurs (Docker / Podman) > Exécution"
niveau: N3
faq: false
mots_cles: [Docker, Restarting, Exited, docker logs, code de sortie 137, 139, 1, restart policy]
systemes: [Docker Engine, Podman, Docker Compose]
references: ["docker logs", "docker inspect"]
maj: 2026-12
---

## Symptômes

`docker ps` affiche `Restarting (1) 5 seconds ago` ou le conteneur est en `Exited` juste après le démarrage.

## Diagnostic

```bash
docker ps -a --filter name=appli
docker logs --tail 100 appli
docker inspect appli --format '{{.State.ExitCode}} {{.State.OOMKilled}} {{.State.Error}}'
docker events --since 10m --filter container=appli
```

| Code de sortie | Signification |
|---|---|
| 0 | Le processus principal s'est terminé normalement (commande qui ne reste pas au premier plan) |
| 1 | Erreur applicative (configuration, variable manquante) : lire les logs |
| 126 / 127 | Commande non exécutable / introuvable (ENTRYPOINT, CRLF dans un script) |
| 137 | Tué (SIGKILL) : souvent **OOMKilled** (limite mémoire) ou `docker stop` |
| 139 | Erreur de segmentation |

## Résolution

1. Corriger la configuration indiquée dans les logs (variables d'environnement, fichier monté absent, base de données injoignable).
2. Tester l'image interactivement : `docker run --rm -it --entrypoint sh image:tag`.
3. OOMKilled : augmenter la limite (`mem_limit` / `deploy.resources.limits.memory`) ou réduire la consommation.
4. Dépendance pas encore prête (base de données) : `depends_on` avec `condition: service_healthy` et un `healthcheck`.
5. Le processus principal doit rester au premier plan (pas de service lancé en arrière-plan dans l'ENTRYPOINT).

## Vérification

`docker ps` montre le conteneur `Up` (et `healthy` s'il a un healthcheck) depuis plusieurs minutes.

## Escalader si

Image fournie par un éditeur : remonter les logs et la version de l'image.
