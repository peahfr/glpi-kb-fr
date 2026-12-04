---
id: BDD-017
titre: "MariaDB / MySQL : la réplication s'est arrêtée"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N3
faq: false
mots_cles: [MariaDB, MySQL, réplication, SHOW REPLICA STATUS, Slave_SQL_Running, Last_SQL_Error, GTID]
systemes: [MariaDB 10.6+, MySQL 8.x]
references: ["https://mariadb.com/kb/en/replication-overview/", "https://dev.mysql.com/doc/refman/8.4/en/replication.html"]
maj: 2026-12
---

## Symptômes

Le réplica n'est plus à jour ; la supervision signale un retard croissant ou un fil de réplication arrêté.

## Diagnostic

```sql
SHOW REPLICA STATUS\G
```

(`SHOW SLAVE STATUS\G` sur les versions plus anciennes.)

- `Replica_IO_Running` (ou `Slave_IO_Running`) = No : connexion au primaire impossible (réseau, compte, binlog absent).
- `Replica_SQL_Running` = No : une requête a échoué ; voir `Last_SQL_Error` (souvent une clé en double, erreur 1062, ou une ligne absente, erreur 1032).
- `Seconds_Behind_Master` : retard en secondes.

## Résolution

1. Fil IO : vérifier la connectivité, le compte de réplication, et que le binlog demandé existe encore sur le primaire.
2. Fil SQL : comprendre **pourquoi** les données ont divergé (écriture directe sur le réplica, réplica non en lecture seule). Passer le réplica en `read_only` (ou `super_read_only` sur MySQL).
3. Ignorer une transaction en erreur n'est qu'un dépannage, qui laisse des données divergentes ; la solution fiable est de **reconstruire** le réplica depuis une sauvegarde cohérente du primaire (mariabackup / MySQL Shell clone), puis de relancer la réplication en mode GTID.

## Vérification

Les deux fils sont à `Yes` et le retard revient à 0.

## Escalader si

Divergences fréquentes : revoir l'architecture (écritures uniquement sur le primaire, proxy de type MaxScale ou ProxySQL).
