---
id: BDD-018
titre: "Base de données : requêtes bloquées par des verrous ou interblocages (deadlocks)"
categorie: "Bases de données > Performances"
niveau: N3
faq: false
mots_cles: [verrou, lock, deadlock, interblocage, pg_blocking_pids, innodb_trx, blocking_session_id]
systemes: [PostgreSQL, MariaDB, MySQL, SQL Server]
references: ["https://www.postgresql.org/docs/current/explicit-locking.html", "https://dev.mysql.com/doc/refman/8.4/en/innodb-deadlocks.html"]
maj: 2026-12
---

## Symptômes

L'application se fige sur certaines opérations, ou les journaux affichent « Deadlock found when trying to get lock » / « deadlock detected ».

## Diagnostic

**PostgreSQL** :

```sql
SELECT pid, pg_blocking_pids(pid) AS bloque_par, state, now() - xact_start AS duree, left(query, 80) AS requete
FROM pg_stat_activity WHERE cardinality(pg_blocking_pids(pid)) > 0;
```

**MariaDB / MySQL** : `SHOW ENGINE INNODB STATUS\G` (section *LATEST DETECTED DEADLOCK*) et `SELECT * FROM information_schema.innodb_trx;`.

**SQL Server** : `SELECT session_id, blocking_session_id, wait_type, wait_time FROM sys.dm_exec_requests WHERE blocking_session_id <> 0;`

## Causes probables

- Transaction laissée ouverte par l'application (ou par un utilisateur dans un outil d'administration).
- Deux traitements qui mettent à jour les mêmes lignes dans un ordre différent (interblocage).
- Requête lente sans index qui verrouille longtemps (BDD-003).

## Résolution

1. Blocage ponctuel : identifier la session en tête de chaîne, prévenir son propriétaire, puis la terminer si nécessaire (`SELECT pg_terminate_backend(pid);`, `KILL <id>;`).
2. Interblocages récurrents : transmettre le détail à l'équipe applicative (ordre d'accès aux tables, transactions plus courtes, index).
3. Ajouter les index manquants sur les colonnes utilisées dans les mises à jour.

## Vérification

Plus aucune session bloquée et les interblocages disparaissent des journaux.

## Escalader si

Blocages en production aux heures de pointe : analyse approfondie par un DBA avec l'équipe de développement.
