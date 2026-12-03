---
id: BDD-005
titre: "Mot de passe root MariaDB / MySQL perdu"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N2
faq: false
mots_cles: [mot de passe root MySQL, MariaDB root, skip-grant-tables, ALTER USER, unix_socket, Access denied for user root]
systemes: [MariaDB, MySQL]
references: ["ALTER USER"]
maj: 2026-12
---

## Symptômes

`ERROR 1045 (28000): Access denied for user 'root'@'localhost'`.

## Diagnostic

Sur Debian/Ubuntu, MariaDB utilise souvent l'authentification **unix_socket** pour root : tester d'abord `sudo mariadb` (sans mot de passe), qui suffit souvent.

## Résolution

Si `sudo mariadb` ne fonctionne pas :

```bash
systemctl stop mariadb
mysqld_safe --skip-grant-tables --skip-networking &      # aucune authentification, accès local seulement
mariadb -u root
```

```sql
FLUSH PRIVILEGES;                                        -- recharge les tables de droits
ALTER USER 'root'@'localhost' IDENTIFIED BY 'NouveauMotDePasseRobuste';
-- ou, pour revenir à l'authentification par socket (MariaDB) :
-- ALTER USER 'root'@'localhost' IDENTIFIED VIA unix_socket;
```

```bash
mysqladmin -u root -p shutdown       # arrêter l'instance temporaire
systemctl start mariadb
```

Pendant l'opération, la base est accessible localement sans mot de passe : la faire rapidement, avec `--skip-networking`. Enregistrer le nouveau mot de passe dans le coffre-fort.

## Vérification

`mariadb -u root -p` fonctionne avec le nouveau mot de passe et l'instance tourne normalement via systemd.

## Escalader si

Instance gérée par un service cloud (RDS, Azure Database) : utiliser la fonction de réinitialisation du fournisseur (AWS-012, AZ-011).
