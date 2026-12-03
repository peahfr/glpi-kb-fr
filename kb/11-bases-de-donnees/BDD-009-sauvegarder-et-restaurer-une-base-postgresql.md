---
id: BDD-009
titre: "Sauvegarder et restaurer une base PostgreSQL"
categorie: "Bases de données > PostgreSQL"
niveau: N2
faq: false
mots_cles: [pg_dump, pg_restore, pg_dumpall, sauvegarde PostgreSQL, format custom, pgBackRest, PITR]
systemes: [PostgreSQL 14+]
references: ["man pg_dump", "man pg_restore"]
maj: 2026-12
---

## Symptômes

Besoin de sauvegarder ou de restaurer une base PostgreSQL.

## Diagnostic

- Dump logique (`pg_dump`) : simple, portable entre versions, adapté jusqu'à quelques centaines de Go.
- Sauvegarde physique continue avec restauration à un instant précis (PITR) : **pgBackRest** ou **Barman**, pour les bases critiques.

## Résolution

**Sauvegarde (format custom, compressé, restauration sélective possible)** :

```bash
sudo -u postgres pg_dump -Fc -d appdb -f /sauvegardes/appdb_$(date +%F).dump
sudo -u postgres pg_dumpall --globals-only > /sauvegardes/globals_$(date +%F).sql   # rôles et tablespaces
```

**Restauration** :

```bash
sudo -u postgres psql -f /sauvegardes/globals_2026-12-01.sql            # si nouveau serveur
sudo -u postgres createdb -O app appdb_restau
sudo -u postgres pg_restore -d appdb_restau -j 4 --no-owner --role=app /sauvegardes/appdb_2026-12-01.dump
```

`-j 4` parallélise la restauration. Lister le contenu d'un dump : `pg_restore -l fichier.dump`.

## Vérification

Restauration testée régulièrement sur un serveur de test ; comptage de lignes sur les tables principales identique.

## Escalader si

Besoin de restauration à une heure précise ou RPO de quelques minutes : mettre en place pgBackRest avec archivage WAL (N3).
