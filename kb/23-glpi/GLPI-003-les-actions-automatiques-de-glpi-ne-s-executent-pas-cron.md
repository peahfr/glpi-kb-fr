---
id: GLPI-003
titre: "Les actions automatiques de GLPI ne s'exécutent pas (cron)"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [GLPI cron, actions automatiques, front/cron.php, mode CLI, mailgate, notifications en attente, queuednotification]
systemes: [GLPI 10/11/12]
references: ["Configuration > Actions automatiques", "php front/cron.php --force <action>"]
maj: 2026-12
---

## Symptômes

Les e-mails de notification ne partent plus, les tickets ne sont plus créés depuis la messagerie, les tâches planifiées (clôture automatique, alertes) ne se déclenchent pas ; *Actions automatiques* affiche des dates de dernière exécution anciennes.

## Diagnostic

1. *Configuration > Actions automatiques* : mode de chaque action (**GLPI** = déclenchée par la navigation des utilisateurs ; **CLI** = déclenchée par le planificateur du serveur) et date de dernière exécution.
2. Sur le serveur, la crontab de l'utilisateur du serveur web contient-elle l'appel à `front/cron.php` ?

```bash
crontab -l -u www-data
```

3. Journaux : dossier `files/_log/` de GLPI (`cron.log`, `php-errors.log`).

## Résolution

1. Passer les actions en **mode CLI** (plus fiable) et ajouter la tâche dans la crontab de l'utilisateur web :

```
* * * * * /usr/bin/php /var/www/glpi/front/cron.php
```

2. Exécuter une action précise à la main pour tester : `sudo -u www-data php /var/www/glpi/front/cron.php --force mailgate`.
3. Une action bloquée en état « En cours d'exécution » depuis longtemps : la remettre à l'état planifié depuis sa fiche.
4. Lancer cron.php avec le **même utilisateur** que le serveur web (sinon problèmes de droits sur les fichiers de cache et de session).

## Vérification

Les dates de dernière exécution se mettent à jour chaque minute et la file des notifications se vide.

## Escalader si

Une action échoue systématiquement (erreur dans les journaux) : traiter l'erreur (connexion SMTP/IMAP, LDAP) selon GLPI-004 / GLPI-005.
