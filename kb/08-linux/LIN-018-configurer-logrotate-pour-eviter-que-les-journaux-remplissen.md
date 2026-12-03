---
id: LIN-018
titre: "Configurer logrotate pour éviter que les journaux remplissent le disque"
categorie: "Linux > Journaux"
niveau: N2
faq: false
mots_cles: [logrotate, rotation des journaux, copytruncate, compress, logs volumineux, postrotate]
systemes: [Debian, Ubuntu, RHEL]
references: ["man logrotate"]
maj: 2026-12
---

## Symptômes

Un journal applicatif atteint plusieurs gigaoctets et remplit `/var/log`.

## Diagnostic

```bash
ls -lhS /var/log | head
cat /etc/logrotate.d/*            # règles existantes
logrotate -d /etc/logrotate.conf  # simulation (debug)
```

## Résolution

Créer `/etc/logrotate.d/appli` :

```
/var/log/appli/*.log {
    daily
    rotate 14
    maxsize 500M
    compress
    delaycompress
    missingok
    notifempty
    create 0640 appli appli
    sharedscripts
    postrotate
        systemctl reload appli >/dev/null 2>&1 || true
    endscript
}
```

- Si l'application ne sait pas rouvrir ses fichiers : remplacer `create` + `postrotate` par `copytruncate` (risque de perdre quelques lignes au moment de la rotation).
- `maxsize` déclenche une rotation anticipée si le fichier grossit trop vite (logrotate doit tourner assez souvent : timer `logrotate.timer` quotidien par défaut, le passer en horaire si besoin).

Tester : `logrotate -f /etc/logrotate.d/appli`.

## Vérification

Des fichiers `app.log.1`, `app.log.2.gz` apparaissent et la taille totale reste maîtrisée.

## Escalader si

L'application écrit des volumes anormaux (mode debug laissé actif) : corriger le niveau de journalisation.
