---
id: DOCK-008
titre: "Les journaux des conteneurs remplissent le disque"
categorie: "Conteneurs (Docker / Podman) > Stockage"
niveau: N3
faq: false
mots_cles: [json-file, max-size, journaux conteneurs, log-driver, -json.log, rotation logs Docker]
systemes: [Docker Engine]
references: ["/etc/docker/daemon.json (log-opts)"]
maj: 2026-12
---

## Symptômes

Les fichiers `/var/lib/docker/containers/<id>/<id>-json.log` font plusieurs Go.

## Diagnostic

```bash
du -sh /var/lib/docker/containers/*/*-json.log | sort -h | tail
docker inspect --format '{{.Name}} {{.HostConfig.LogConfig}}' $(docker ps -q)
```

Par défaut, le pilote `json-file` ne fait **aucune rotation**.

## Résolution

1. Configuration globale dans `/etc/docker/daemon.json`, puis `systemctl restart docker` :

```json
{
  "log-driver": "json-file",
  "log-opts": { "max-size": "50m", "max-file": "5" }
}
```

   ou le pilote `local`, plus compact, qui fait la rotation par défaut. Cela ne s'applique qu'aux **nouveaux** conteneurs : recréer les conteneurs existants (`docker compose up -d --force-recreate`).
2. Par service dans Compose :

```yaml
logging:
  driver: json-file
  options: { max-size: "50m", max-file: "5" }
```

3. Urgence sur un conteneur en cours : `truncate -s 0 /var/lib/docker/containers/<id>/<id>-json.log`.
4. Centraliser les journaux (Loki, Elasticsearch, syslog) plutôt que de les garder sur l'hôte (SUP-008).

## Vérification

Les fichiers de journaux ne dépassent plus la taille définie.

## Escalader si

Une application produit des volumes anormaux de journaux : réduire son niveau de verbosité.
