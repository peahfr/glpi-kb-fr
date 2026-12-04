---
id: SUP-012
titre: "Prometheus : métriques manquantes depuis node_exporter (collecteurs, textfile)"
categorie: "Supervision et observabilité > Prometheus"
niveau: N2
faq: false
mots_cles: [node_exporter, collecteur, textfile collector, métriques manquantes, Prometheus, systemd]
systemes: [Prometheus, node_exporter, Linux]
references: ["https://github.com/prometheus/node_exporter"]
maj: 2026-12
---

## Symptômes

La cible est *UP* dans Prometheus, mais certaines métriques attendues (services systemd, état RAID, métrique maison) n'existent pas.

## Diagnostic

1. Lister ce que l'exportateur expose réellement : `curl -s http://srv01:9100/metrics | grep node_systemd`.
2. Certains collecteurs sont **désactivés par défaut** (par exemple `systemd`, `processes`) et s'activent par option de démarrage.
3. Métriques maison : elles passent par le collecteur *textfile*.

## Résolution

1. Activer les collecteurs voulus dans le service systemd de node_exporter :

```ini
ExecStart=/usr/local/bin/node_exporter --collector.systemd --collector.textfile.directory=/var/lib/node_exporter/textfile
```

2. Métrique maison : un script (cron) écrit un fichier `.prom` au format texte de Prometheus dans ce dossier, en écrivant d'abord un fichier temporaire puis en le renommant (écriture atomique) :

```bash
echo "backup_last_success_timestamp_seconds $(date +%s)" > /var/lib/node_exporter/textfile/backup.prom.$$ && \
mv /var/lib/node_exporter/textfile/backup.prom.$$ /var/lib/node_exporter/textfile/backup.prom
```

3. Recharger systemd et redémarrer node_exporter.

## Vérification

La métrique apparaît dans `/metrics` puis dans l'explorateur de Prometheus.

## Escalader si

Trop de métriques (forte cardinalité) : ne pas activer tous les collecteurs, limiter aux besoins.
