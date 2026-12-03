---
id: BDD-007
titre: "PostgreSQL : disque saturé par les fichiers WAL"
categorie: "Bases de données > PostgreSQL"
niveau: N3
faq: false
mots_cles: [WAL, pg_wal, disque plein PostgreSQL, slot de réplication, archive_command, max_wal_size]
systemes: [PostgreSQL 14+]
references: ["pg_replication_slots", "pg_stat_archiver"]
maj: 2026-12
---

## Symptômes

Le répertoire `pg_wal` grossit sans cesse jusqu'à remplir le disque ; PostgreSQL s'arrête (`PANIC: could not write to file "pg_wal/…": No space left on device`).

## Diagnostic

```sql
SELECT slot_name, active, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS retenu
FROM pg_replication_slots;
SELECT * FROM pg_stat_archiver;          -- failed_count, last_failed_wal
```

## Causes probables

- **Slot de réplication inactif** (réplica arrêté, outil de CDC supprimé) : PostgreSQL conserve tous les WAL pour lui.
- `archive_command` en échec (destination pleine, droits) : les WAL ne sont jamais recyclés.
- Pic d'écritures avec un `max_wal_size` élevé.

## Résolution

1. **Ne jamais supprimer les fichiers de `pg_wal` à la main** : cela corrompt l'instance.
2. Slot orphelin confirmé : `SELECT pg_drop_replication_slot('nom_du_slot');`.
3. Archivage : corriger la destination ou la commande ; une fois l'archivage reparti, les WAL sont recyclés automatiquement.
4. Si le disque est déjà plein et l'instance arrêtée : agrandir le volume (LIN-006) ou déplacer temporairement d'autres fichiers, puis redémarrer et corriger la cause.
5. Prévention (PostgreSQL ≥ 13) : `max_slot_wal_keep_size = '50GB'` pour plafonner ce qu'un slot peut retenir.

## Vérification

La taille de `pg_wal` redescend après quelques checkpoints (`CHECKPOINT;` pour accélérer).

## Escalader si

L'instance ne redémarre pas après l'incident : restauration depuis sauvegarde (BDD-009).
