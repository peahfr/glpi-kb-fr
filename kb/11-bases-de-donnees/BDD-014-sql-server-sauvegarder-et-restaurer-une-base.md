---
id: BDD-014
titre: "SQL Server : sauvegarder et restaurer une base"
categorie: "Bases de données > SQL Server"
niveau: N2
faq: false
mots_cles: [SQL Server, sauvegarde, restauration, BACKUP DATABASE, RESTORE, WITH MOVE, VERIFYONLY]
systemes: [SQL Server 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/sql/relational-databases/backup-restore/back-up-and-restore-of-sql-server-databases"]
maj: 2026-12
---

## Symptômes

Une base doit être sauvegardée avant une mise à jour applicative, copiée vers un environnement de test, ou restaurée après une erreur.

## Diagnostic

1. Mode de récupération et historique des sauvegardes :

```sql
SELECT database_name, type, backup_finish_date FROM msdb.dbo.backupset ORDER BY backup_finish_date DESC;
```

(`D` complète, `I` différentielle, `L` journal).

## Résolution

1. Sauvegarde complète ponctuelle (sans casser la chaîne des sauvegardes planifiées) :

```sql
BACKUP DATABASE [AppDB] TO DISK = N'E:\Backup\AppDB_avant_maj.bak' WITH COPY_ONLY, COMPRESSION, CHECKSUM;
RESTORE VERIFYONLY FROM DISK = N'E:\Backup\AppDB_avant_maj.bak' WITH CHECKSUM;
```

2. Restauration sur un autre serveur ou sous un autre nom :

```sql
RESTORE FILELISTONLY FROM DISK = N'E:\Backup\AppDB_avant_maj.bak';
RESTORE DATABASE [AppDB_TEST] FROM DISK = N'E:\Backup\AppDB_avant_maj.bak'
WITH MOVE 'AppDB' TO 'D:\Data\AppDB_TEST.mdf', MOVE 'AppDB_log' TO 'L:\Log\AppDB_TEST.ldf', RECOVERY;
```

3. Après restauration sur un autre serveur : recréer ou réassocier les connexions SQL (utilisateurs orphelins).

## Vérification

La base restaurée est en ligne, `DBCC CHECKDB` ne signale pas d'erreur, et l'application de test s'y connecte.

## Escalader si

Restauration à un instant précis (avant une erreur) : nécessite la chaîne des sauvegardes de journal ; à mener avec un DBA.
