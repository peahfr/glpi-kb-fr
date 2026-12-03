---
id: BDD-003
titre: "Identifier les requêtes SQL lentes"
categorie: "Bases de données > Performances"
niveau: N2
faq: false
mots_cles: [requêtes lentes, slow query log, EXPLAIN, index manquant, pg_stat_statements, mysqldumpslow, performance base]
systemes: [MariaDB, MySQL, PostgreSQL]
references: ["EXPLAIN", "pg_stat_statements", "mysqldumpslow"]
maj: 2026-12
---

## Symptômes

Application lente, CPU ou disque du serveur de base de données saturés, 504 sur certaines pages.

## Diagnostic

**MariaDB / MySQL** — activer le journal des requêtes lentes :

```sql
SET GLOBAL slow_query_log = 1;
SET GLOBAL long_query_time = 1;            -- secondes
SET GLOBAL log_queries_not_using_indexes = 1;
SHOW VARIABLES LIKE 'slow_query_log_file';
```

Puis résumer : `mysqldumpslow -s t -t 10 /var/lib/mysql/serveur-slow.log`.

**PostgreSQL** — avec l'extension `pg_stat_statements` (à ajouter dans `shared_preload_libraries`) :

```sql
SELECT calls, round(total_exec_time) AS total_ms, round(mean_exec_time) AS moyenne_ms, left(query, 120)
FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 10;
```

Requêtes en cours : `SHOW FULL PROCESSLIST;` (MySQL) ou `SELECT pid, now()-query_start AS duree, state, query FROM pg_stat_activity WHERE state <> 'idle' ORDER BY duree DESC;` (PostgreSQL).

## Résolution

1. Analyser la requête avec `EXPLAIN` (`EXPLAIN ANALYZE` sous PostgreSQL) : un parcours complet (`type: ALL`, `Seq Scan`) sur une grosse table indique un **index manquant**.
2. Créer l'index adapté aux colonnes du `WHERE` / `JOIN` (en heures creuses pour les grosses tables ; `CREATE INDEX CONCURRENTLY` sous PostgreSQL).
3. Mettre à jour les statistiques (`ANALYZE TABLE` / `ANALYZE`).
4. Vérifier le dimensionnement mémoire (`innodb_buffer_pool_size` ≈ 50-70 % de la RAM d'un serveur dédié ; `shared_buffers` ≈ 25 % sous PostgreSQL).

## Vérification

La requête passe sous le seuil et la charge du serveur diminue.

## Escalader si

Requêtes générées par un logiciel tiers : remonter à l'éditeur avec le plan d'exécution.
