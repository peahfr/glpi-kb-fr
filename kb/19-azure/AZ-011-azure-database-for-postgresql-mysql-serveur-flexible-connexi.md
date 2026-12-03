---
id: AZ-011
titre: "Azure Database for PostgreSQL/MySQL (serveur flexible) : connexion impossible"
categorie: "Microsoft Azure > Bases de données"
niveau: N2
faq: false
mots_cles: [Azure Database for PostgreSQL, Azure Database for MySQL, serveur flexible, règle de pare-feu, SSL requis, réinitialiser mot de passe admin, accès privé]
systemes: [Azure Database for PostgreSQL – Flexible Server, Azure Database for MySQL – Flexible Server]
references: ["az postgres flexible-server firewall-rule create", "az postgres flexible-server update --admin-password"]
maj: 2026-12
---

## Symptômes

`no pg_hba.conf entry for host` / `Client with IP address is not allowed to connect`, `SSL connection is required`, ou `password authentication failed`.

## Diagnostic

1. Mode réseau du serveur : **accès public** (règles de pare-feu par IP) ou **accès privé** (intégration VNet / point de terminaison privé) ? En accès privé, seuls les réseaux connectés (VPN, peering) peuvent joindre le serveur et la résolution DNS doit être privée (AZ-010).
2. Le client impose-t-il TLS ? (`sslmode=require` pour PostgreSQL ; `--ssl-mode=REQUIRED` pour MySQL.)
3. Nom d'utilisateur : format `admin` (serveur flexible) — l'ancien format `admin@serveur` concernait les serveurs uniques retirés.

## Résolution

1. Autoriser l'IP source (accès public) :

```bash
az postgres flexible-server firewall-rule create -g rg-data -n pg-app --rule-name poste-admin \
  --start-ip-address 203.0.113.10 --end-ip-address 203.0.113.10
```

2. Activer TLS côté client (et ne pas désactiver `require_secure_transport` côté serveur).
3. Réinitialiser le mot de passe administrateur :

```bash
az postgres flexible-server update -g rg-data -n pg-app --admin-password '<NouveauMotDePasse>'
# MySQL : az mysql flexible-server update -g rg-data -n my-app --admin-password '<…>'
```

4. Préférer l'authentification **Microsoft Entra ID** pour les humains et les identités managées pour les applications.

## Vérification

`psql "host=pg-app.postgres.database.azure.com dbname=appdb user=admin sslmode=require"` se connecte.

## Escalader si

Performance ou saturation du serveur (connexions, CPU) : voir BDD-002/BDD-003 et la mise à l'échelle du niveau de calcul.
