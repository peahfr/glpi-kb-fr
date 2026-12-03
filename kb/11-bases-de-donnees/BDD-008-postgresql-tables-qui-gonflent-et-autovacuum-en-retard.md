---
id: BDD-008
titre: "PostgreSQL : tables qui gonflent et autovacuum en retard"
categorie: "Bases de données > PostgreSQL"
niveau: N3
faq: false
mots_cles: [VACUUM, autovacuum, bloat, tuples morts, n_dead_tup, wraparound, pg_stat_user_tables]
systemes: [PostgreSQL 14+]
references: ["pg_stat_user_tables", "Documentation VACUUM"]
maj: 2026-12
---

## Symptômes

Tables beaucoup plus volumineuses que leur contenu réel, performances qui se dégradent, avertissement `database must be vacuumed within … transactions`.

## Diagnostic

```sql
SELECT relname, n_live_tup, n_dead_tup, last_autovacuum, last_autoanalyze
FROM pg_stat_user_tables ORDER BY n_dead_tup DESC LIMIT 10;

SELECT datname, age(datfrozenxid) FROM pg_database ORDER BY 2 DESC;   -- proche de 2 milliards = urgence
```

Transactions longues qui bloquent le nettoyage :

```sql
SELECT pid, now()-xact_start AS duree, state, left(query,80) FROM pg_stat_activity
WHERE xact_start IS NOT NULL ORDER BY duree DESC LIMIT 5;
```

## Résolution

1. Terminer les transactions oubliées (`idle in transaction`) : `SELECT pg_terminate_backend(<pid>);` et régler `idle_in_transaction_session_timeout`.
2. Lancer un nettoyage manuel sur la table : `VACUUM (VERBOSE, ANALYZE) nom_table;`.
3. Rendre l'autovacuum plus agressif sur les grosses tables très modifiées :

```sql
ALTER TABLE evenements SET (autovacuum_vacuum_scale_factor = 0.02, autovacuum_analyze_scale_factor = 0.01);
```

4. Récupérer l'espace d'une table très gonflée : `VACUUM FULL` (verrou exclusif, à planifier) ou l'extension `pg_repack` (sans blocage prolongé).

## Vérification

`n_dead_tup` reste faible et `age(datfrozenxid)` diminue après les passages d'autovacuum.

## Escalader si

Risque de *wraparound* imminent : intervention prioritaire, l'instance peut passer en lecture seule.
