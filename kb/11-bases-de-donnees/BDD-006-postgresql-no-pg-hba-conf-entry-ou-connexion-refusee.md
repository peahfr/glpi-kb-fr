---
id: BDD-006
titre: "PostgreSQL : « no pg_hba.conf entry » ou connexion refusée"
categorie: "Bases de données > PostgreSQL"
niveau: N2
faq: false
mots_cles: [PostgreSQL, pg_hba.conf, no pg_hba.conf entry, listen_addresses, connection refused, password authentication failed, scram-sha-256]
systemes: [PostgreSQL 14+]
references: ["Documentation pg_hba.conf"]
maj: 2026-12
---

## Symptômes

- `FATAL: no pg_hba.conf entry for host "10.0.0.50", user "app", database "appdb"`
- `could not connect to server: Connection refused`
- `FATAL: password authentication failed for user "app"`

## Diagnostic

```bash
ss -tlnp | grep 5432                    # 127.0.0.1:5432 = écoute locale uniquement
sudo -u postgres psql -c "SHOW listen_addresses;" -c "SHOW hba_file;"
```

## Résolution

1. **Connection refused** : écouter sur l'interface réseau (`postgresql.conf`) puis **redémarrer** :

```
listen_addresses = 'localhost,10.0.0.20'
```

2. **no pg_hba.conf entry** : ajouter une règle précise dans `pg_hba.conf` (l'ordre compte, la première règle correspondante s'applique) :

```
# TYPE  BASE    UTILISATEUR  ADRESSE         MÉTHODE
host    appdb   app          10.0.0.50/32    scram-sha-256
```

   puis recharger : `sudo -u postgres psql -c "SELECT pg_reload_conf();"`.
3. **password authentication failed** : redéfinir le mot de passe (`ALTER ROLE app WITH PASSWORD '…';`). Après migration de `md5` vers `scram-sha-256`, les anciens mots de passe doivent être redéfinis.
4. Ouvrir le port 5432 au pare-feu, uniquement pour les sources nécessaires (LIN-020).

## Vérification

`psql -h 10.0.0.20 -U app -d appdb` se connecte depuis le serveur applicatif.

## Escalader si

Besoin d'un accès depuis Internet : passer par un VPN ou un bastion, jamais exposer PostgreSQL directement.
