---
id: BDD-013
titre: "SQL Server : journal des transactions plein (erreur 9002)"
categorie: "Bases de données > SQL Server"
niveau: N2
faq: false
mots_cles: [SQL Server, journal des transactions, 9002, log full, log_reuse_wait_desc, mode de récupération, sauvegarde du journal]
systemes: [SQL Server 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/sql/relational-databases/logs/troubleshoot-a-full-transaction-log-sql-server-error-9002"]
maj: 2026-12
---

## Symptômes

L'application renvoie « The transaction log for database '...' is full due to 'LOG_BACKUP' » (erreur 9002), ou le fichier `.ldf` occupe tout le disque.

## Diagnostic

```sql
SELECT name, recovery_model_desc, log_reuse_wait_desc FROM sys.databases;
DBCC SQLPERF(LOGSPACE);
```

`log_reuse_wait_desc` indique ce qui empêche la réutilisation du journal :
- `LOG_BACKUP` : base en mode de récupération **complet** sans sauvegarde régulière du journal (cas le plus fréquent) ;
- `ACTIVE_TRANSACTION` : une longue transaction ouverte ;
- `REPLICATION` / `AVAILABILITY_REPLICA` : réplication ou groupe de disponibilité en retard.

## Résolution

1. `LOG_BACKUP` : faire une sauvegarde du journal, puis planifier ces sauvegardes (toutes les 15 à 60 minutes) :

```sql
BACKUP LOG [AppDB] TO DISK = N'E:\Backup\AppDB_log.trn' WITH COMPRESSION, CHECKSUM;
```

2. Si la restauration à un instant précis n'est pas nécessaire, passer la base en mode **simple** (décision à valider avec le métier).
3. Transaction longue : identifier la session (`DBCC OPENTRAN`) et voir avec l'application.
4. Réduire le fichier une seule fois après correction (`DBCC SHRINKFILE`), puis ne pas en faire une tâche récurrente.

## Vérification

`log_reuse_wait_desc` vaut `NOTHING` et le pourcentage utilisé du journal baisse après chaque sauvegarde.

## Escalader si

Disque plein au point de bloquer l'instance : ajouter un fichier journal sur un autre volume en urgence, puis traiter la cause.
