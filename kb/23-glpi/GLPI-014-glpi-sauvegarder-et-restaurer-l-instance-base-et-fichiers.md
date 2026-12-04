---
id: GLPI-014
titre: "GLPI : sauvegarder et restaurer l'instance (base et fichiers)"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [GLPI, sauvegarde, restauration, mysqldump, files, config, marketplace, migration serveur]
systemes: [GLPI 10 / 11, MariaDB, MySQL]
references: ["https://glpi-install.readthedocs.io/fr/latest/"]
maj: 2026-12
---

## Symptômes

Avant une mise à jour (GLPI-007), une migration de serveur, ou pour la sauvegarde quotidienne, il faut une copie complète et restaurable de GLPI.

## Diagnostic

Une instance GLPI se compose de :
- la **base de données** ;
- le dossier des **données** (`files/`, ou le répertoire défini par `GLPI_VAR_DIR`, souvent `/var/lib/glpi`) : documents joints, sessions, cache ;
- le dossier de **configuration** (`config/` ou `/etc/glpi`), qui contient la connexion à la base et la clé de chiffrement `glpicrypt.key` ;
- les **plugins** (`plugins/` et `marketplace/`).

Sans la clé de chiffrement, les mots de passe stockés (LDAP, collecteurs, API) ne peuvent pas être déchiffrés après restauration.

## Résolution

1. Sauvegarde de la base (cohérente sans arrêter le service) :

```bash
mysqldump --single-transaction --routines --triggers glpi | gzip > glpi-$(date +%F).sql.gz
```

2. Sauvegarde des dossiers : `tar czf glpi-fichiers-$(date +%F).tgz /var/lib/glpi /etc/glpi /var/www/glpi/plugins /var/www/glpi/marketplace`.
3. Stocker hors du serveur, chiffré, et superviser l'exécution (SUP-016).
4. Restauration : même version de GLPI, restaurer les dossiers puis la base (`gunzip < glpi.sql.gz | mysql glpi`), vérifier les droits des fichiers, puis vérifier la cohérence (`php bin/console db:check` selon la version).

## Vérification

Une restauration sur un serveur de test affiche les tickets, les documents joints et permet la connexion LDAP.

## Escalader si

Restauration vers une version plus récente : restaurer d'abord à l'identique, puis suivre la procédure de mise à jour (GLPI-007).
