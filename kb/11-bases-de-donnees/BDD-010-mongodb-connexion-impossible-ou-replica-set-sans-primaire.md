---
id: BDD-010
titre: "MongoDB : connexion impossible ou replica set sans primaire"
categorie: "Bases de données > MongoDB"
niveau: N3
faq: false
mots_cles: [MongoDB, replica set, no primary, rs.status, bindIp, authentification MongoDB, MongoServerSelectionError, Atlas]
systemes: [MongoDB 6/7/8, MongoDB Atlas]
references: ["mongosh : rs.status()", "/etc/mongod.conf"]
maj: 2026-12
---

## Symptômes

`MongoServerSelectionError: connection refused` / `Server selection timed out`, ou écritures refusées : `not primary`.

## Diagnostic

```bash
ss -tlnp | grep 27017                      # écoute locale seulement ?
grep -A3 "^net:" /etc/mongod.conf          # bindIp
mongosh "mongodb://admin@mongo1:27017/?authSource=admin" --eval "rs.status().members.map(m => m.name + ' ' + m.stateStr)"
journalctl -u mongod -n 50
```

## Causes probables

- `bindIp: 127.0.0.1` (valeur par défaut) : aucune connexion distante.
- Replica set : majorité des membres injoignable → **plus de primaire** (élection impossible), ou noms d'hôtes déclarés dans la configuration non résolubles par les clients.
- Authentification : mauvaise `authSource`, utilisateur créé dans une autre base.
- Atlas : IP source absente de la **liste d'accès réseau** du projet.

## Résolution

1. Écouter sur l'interface privée (`bindIp: 127.0.0.1,10.0.20.31`), activer `security.authorization: enabled`, redémarrer, filtrer le port 27017.
2. Rétablir les membres pour retrouver la majorité ; utiliser un nombre impair de membres (ou un arbitre).
3. Chaîne de connexion avec tous les membres et le nom du replica set : `mongodb://mongo1,mongo2,mongo3/?replicaSet=rs0&authSource=admin`.
4. Atlas : ajouter l'IP (ou le peering/Private Endpoint) dans *Network Access*.

## Vérification

`rs.status()` montre un membre `PRIMARY` et l'application se connecte.

## Escalader si

Forcer une reconfiguration sans majorité (`force: true`) : dernier recours, risque de perte d'écritures.
