---
id: BDD-011
titre: "MongoDB : sauvegarder et restaurer (mongodump / mongorestore)"
categorie: "Bases de données > MongoDB"
niveau: N3
faq: false
mots_cles: [mongodump, mongorestore, sauvegarde MongoDB, oplog, archive gzip, Atlas backup, point-in-time]
systemes: [MongoDB 6/7/8]
references: ["man mongodump", "man mongorestore"]
maj: 2026-12
---

## Symptômes

Besoin de sauvegarder une base MongoDB ou de restaurer des données.

## Diagnostic

- `mongodump` : sauvegarde logique, adaptée aux volumes modérés.
- Gros volumes / reprise à un instant précis : instantanés du stockage cohérents, outils d'entreprise, ou sauvegarde continue d'**Atlas** (restauration à un instant donné).

## Résolution

```bash
# Sauvegarde cohérente d'un replica set (inclut l'oplog pendant la copie)
mongodump --uri "mongodb://backup@mongo1,mongo2,mongo3/?replicaSet=rs0&authSource=admin" \
  --oplog --gzip --archive=/sauvegardes/mongo_$(date +%F).archive

# Restauration dans une instance de test
mongorestore --uri "mongodb://admin@mongo-test:27017/?authSource=admin" \
  --gzip --archive=/sauvegardes/mongo_2026-12-01.archive --oplogReplay --drop
```

- Compte dédié avec le rôle `backup` (et `restore` pour la restauration).
- Restaurer une seule base : `--nsInclude="appdb.*"`.
- Lancer les sauvegardes sur un membre secondaire pour ne pas charger le primaire (`readPreference=secondary`).

## Vérification

Restauration testée régulièrement (VIRT-008) ; nombre de documents identique sur les collections principales (`db.collection.countDocuments()`).

## Escalader si

RPO de quelques minutes exigé : solution de sauvegarde continue (Atlas, Ops Manager, instantanés coordonnés).
