---
id: BDD-016
titre: "PostgreSQL : réplication en retard ou cassée"
categorie: "Bases de données > PostgreSQL"
niveau: N3
faq: false
mots_cles: [PostgreSQL, réplication, streaming replication, retard, replay_lag, slot de réplication, pg_basebackup]
systemes: [PostgreSQL 14 à 18]
references: ["https://www.postgresql.org/docs/current/warm-standby.html"]
maj: 2026-12
---

## Symptômes

Le serveur secondaire affiche des données anciennes, ou ses journaux indiquent « requested WAL segment ... has already been removed ».

## Diagnostic

Sur le primaire :

```sql
SELECT client_addr, state, sent_lsn, replay_lsn, write_lag, replay_lag FROM pg_stat_replication;
SELECT slot_name, active, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS retard FROM pg_replication_slots;
```

Sur le secondaire :

```sql
SELECT now() - pg_last_xact_replay_timestamp() AS retard;
```

## Causes probables

- Réseau saturé ou secondaire sous-dimensionné (disque lent).
- Longues requêtes sur le secondaire qui retardent l'application des changements.
- Segments WAL supprimés sur le primaire avant d'être reçus (pas de slot, `wal_keep_size` trop faible) : réplication cassée.
- Slot de réplication inactif qui retient les WAL et remplit le disque du primaire (BDD-007).

## Résolution

1. Retard simple : vérifier réseau et disques, limiter les requêtes longues sur le secondaire.
2. Réplication cassée : reconstruire le secondaire avec `pg_basebackup -h primaire -D /var/lib/postgresql/18/main -R -X stream -C -S slot_secondaire` (dossier de données vidé au préalable).
3. Slot orphelin qui remplit le disque : le supprimer (`SELECT pg_drop_replication_slot('nom');`) après avoir vérifié qu'il n'est plus utilisé.

## Vérification

`pg_stat_replication` affiche l'état `streaming` avec un retard proche de zéro.

## Escalader si

Bascule (failover) envisagée : passer par l'outil de gestion du cluster (Patroni, repmgr) si présent, jamais à la main sans procédure.
