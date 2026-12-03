---
id: BDD-004
titre: "Sauvegarder et restaurer une base MariaDB / MySQL"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N2
faq: false
mots_cles: [mysqldump, mariadb-dump, sauvegarde base, restauration, single-transaction, mariabackup, xtrabackup]
systemes: [MariaDB, MySQL]
references: ["man mysqldump", "mariabackup"]
maj: 2026-12
---

## Symptômes

Besoin de sauvegarder une base (avant mise à jour applicative, quotidiennement) ou de la restaurer.

## Diagnostic

Taille des bases : `SELECT table_schema, ROUND(SUM(data_length+index_length)/1024/1024) AS Mo FROM information_schema.tables GROUP BY 1;`.

- Jusqu'à quelques dizaines de Go : dump logique (`mariadb-dump` / `mysqldump`).
- Au-delà : sauvegarde physique à chaud (`mariabackup` pour MariaDB, Percona XtraBackup pour MySQL).

## Résolution

**Sauvegarde cohérente sans bloquer (InnoDB)** :

```bash
mariadb-dump --single-transaction --routines --triggers --events glpi | gzip > /sauvegardes/glpi_$(date +%F).sql.gz
# toutes les bases :
mariadb-dump --single-transaction --all-databases --routines --events | gzip > all_$(date +%F).sql.gz
```

Stocker les identifiants dans `/root/.my.cnf` (`chmod 600`) plutôt que sur la ligne de commande.

**Restauration** :

```bash
mariadb -e "CREATE DATABASE glpi_restau CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;"
gunzip < /sauvegardes/glpi_2026-12-01.sql.gz | mariadb glpi_restau
```

Restaurer d'abord dans une base de test, vérifier, puis basculer l'application.

## Vérification

**Tester la restauration** régulièrement : une sauvegarde jamais restaurée n'est pas une sauvegarde. Comparer le nombre de lignes de quelques tables clés.

## Escalader si

Besoin de restaurer à une minute précise (point-in-time) : nécessite les binlogs activés et conservés (N3).
