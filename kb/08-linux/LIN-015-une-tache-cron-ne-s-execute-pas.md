---
id: LIN-015
titre: "Une tâche cron ne s'exécute pas"
categorie: "Linux > Planification"
niveau: N2
faq: false
mots_cles: [cron, crontab, tâche planifiée, PATH cron, timer systemd, script ne s'exécute pas, MAILTO]
systemes: [Debian, Ubuntu, RHEL]
references: ["man 5 crontab", "man systemd.timer"]
maj: 2026-12
---

## Symptômes

Un script fonctionne lancé à la main mais pas depuis la crontab.

## Diagnostic

```bash
crontab -l -u utilisateur
grep CRON /var/log/syslog | tail          # Debian/Ubuntu ; journalctl -u cron (ou crond sur RHEL)
systemctl status cron
```

## Causes probables

- **PATH minimal** dans cron (`/usr/bin:/bin`) : commandes introuvables (`docker`, `node`, `aws`).
- Variables d'environnement absentes (pas de `.bashrc` chargé).
- Caractère `%` non échappé dans la ligne crontab (il signifie « fin de ligne »).
- Script sans droit d'exécution ou fichier avec fins de ligne Windows (CRLF).
- Fichier dans `/etc/cron.d/` sans le champ utilisateur, ou avec un point dans le nom (ignoré).

## Résolution

1. Utiliser des chemins absolus, définir le PATH en tête de crontab et journaliser la sortie :

```
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
30 2 * * * /opt/scripts/sauvegarde.sh >> /var/log/sauvegarde.log 2>&1
```

2. Échapper les `%` : `date +\%F`.
3. `chmod +x` et `dos2unix` sur le script.
4. Alternative plus observable : un **timer systemd** (journal intégré, `systemctl list-timers`).

## Vérification

Le journal de la tâche contient une exécution à l'heure prévue.

## Escalader si

La tâche est critique (sauvegarde) : ajouter une supervision de son exécution (heartbeat).
