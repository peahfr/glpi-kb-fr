---
id: BDD-001
titre: "MariaDB / MySQL ne démarre plus"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N2
faq: false
mots_cles: [MariaDB, MySQL, ne démarre pas, InnoDB, crash recovery, innodb_force_recovery, error.log]
systemes: [MariaDB 10.x/11.x, MySQL 8.x]
references: ["journalctl -u mariadb", "Documentation innodb_force_recovery"]
maj: 2026-12
---

## Symptômes

`systemctl start mariadb` échoue ; applications en erreur « Can't connect to local server through socket ».

## Diagnostic

```bash
journalctl -u mariadb -n 80 --no-pager     # mysql / mysqld selon la distribution
tail -n 80 /var/log/mysql/error.log
df -h /var/lib/mysql                       # disque plein ?
```

Causes visibles dans le journal : disque plein, droits sur `/var/lib/mysql`, paramètre inconnu après une mise à jour (`unknown variable`), mémoire insuffisante (`innodb_buffer_pool_size` trop grand), corruption InnoDB après coupure.

## Résolution

1. Disque plein : libérer de l'espace (LIN-002), purger les binlogs anciens une fois le serveur démarré (`PURGE BINARY LOGS BEFORE NOW() - INTERVAL 7 DAY;`).
2. Paramètre invalide : le commenter dans `/etc/mysql/mariadb.conf.d/*.cnf`.
3. Droits : `chown -R mysql:mysql /var/lib/mysql`.
4. **Corruption InnoDB** (dernier recours, après copie complète de `/var/lib/mysql`) : ajouter `innodb_force_recovery = 1` dans `[mysqld]`, démarrer, faire un **dump** immédiat de toutes les bases, puis restaurer sur une instance propre. Augmenter la valeur progressivement (jusqu'à 4 sans risque important ; 5-6 seulement pour extraire ce qui peut l'être).

## Vérification

`systemctl is-active mariadb` et `mysqladmin status` répondent ; l'application se reconnecte.

## Escalader si

Corruption nécessitant `innodb_force_recovery` ≥ 4 : restaurer depuis la dernière sauvegarde (BDD-004) plutôt que réparer.
