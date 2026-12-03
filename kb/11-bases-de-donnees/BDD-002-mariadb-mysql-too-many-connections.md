---
id: BDD-002
titre: "MariaDB / MySQL : « Too many connections »"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N2
faq: false
mots_cles: [Too many connections, max_connections, SHOW PROCESSLIST, connexions dormantes, wait_timeout, pool de connexions]
systemes: [MariaDB, MySQL]
references: ["SHOW PROCESSLIST", "SHOW STATUS LIKE 'Max_used_connections'"]
maj: 2026-12
---

## Symptômes

Les applications obtiennent `ERROR 1040 (HY000): Too many connections`.

## Diagnostic

MariaDB réserve une connexion supplémentaire à un compte disposant du privilège d'administration (`SUPER`/`CONNECTION ADMIN`) : se connecter en root pour analyser.

```sql
SHOW VARIABLES LIKE 'max_connections';
SHOW STATUS LIKE 'Max_used_connections';
SELECT user, host, command, COUNT(*) FROM information_schema.processlist GROUP BY 1,2,3 ORDER BY 4 DESC;
SHOW FULL PROCESSLIST;
```

- Beaucoup de connexions en `Sleep` → l'application ne ferme pas ses connexions (fuite) ou son pool est surdimensionné.
- Beaucoup de requêtes actives longues → lenteur ou verrous (BDD-003).

## Résolution

1. Urgence : tuer les connexions dormantes anciennes d'une application (`KILL <id>;`).
2. Réduire la durée de vie des connexions inactives : `SET GLOBAL wait_timeout = 600;` (et dans la configuration).
3. Ajuster `max_connections` en fonction de la RAM (chaque connexion consomme de la mémoire), dans `[mysqld]`.
4. Corriger l'application : taille du pool de connexions, fermeture des connexions.

## Vérification

`Max_used_connections` reste sous `max_connections` aux heures de pointe.

## Escalader si

Fuite de connexions dans une application interne : correction par les développeurs.
