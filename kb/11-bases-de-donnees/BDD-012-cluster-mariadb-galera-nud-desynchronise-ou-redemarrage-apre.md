---
id: BDD-012
titre: "Cluster MariaDB Galera : nœud désynchronisé ou redémarrage après arrêt total"
categorie: "Bases de données > MariaDB et MySQL"
niveau: N3
faq: false
mots_cles: [Galera, wsrep, bootstrap, grastate.dat, safe_to_bootstrap, SST, IST, wsrep_cluster_size, split-brain]
systemes: [MariaDB Galera Cluster 10.x/11.x]
references: ["galera_new_cluster", "SHOW STATUS LIKE 'wsrep%'"]
maj: 2026-12
---

## Symptômes

Après une coupure générale, aucun nœud ne redémarre (`WSREP: failed to open gcomm backend connection`) ; ou un nœud reste hors du cluster.

## Diagnostic

```sql
SHOW STATUS LIKE 'wsrep_cluster_size';           -- nombre de nœuds dans le cluster
SHOW STATUS LIKE 'wsrep_local_state_comment';    -- Synced / Donor / Joining
SHOW STATUS LIKE 'wsrep_cluster_status';         -- Primary attendu
```

Arrêt total : sur **chaque** nœud, lire `/var/lib/mysql/grastate.dat` (`seqno`, `safe_to_bootstrap`). Si `seqno: -1`, obtenir la position : `mysqld --wsrep-recover` (ou `galera_recovery`).

## Résolution

1. **Redémarrage après arrêt total** : démarrer en premier le nœud ayant le **seqno le plus élevé** (le plus à jour) ; s'il n'a pas `safe_to_bootstrap: 1`, le positionner à 1 sur ce nœud uniquement, puis :

```bash
galera_new_cluster          # sur ce nœud seulement
systemctl start mariadb     # ensuite sur les autres nœuds, un par un
```

2. **Nœud désynchronisé** : le redémarrer ; il se resynchronise par IST (incrémental) ou SST (copie complète). Pour forcer une SST, supprimer `grastate.dat` sur ce nœud.
3. Toujours un nombre **impair** de nœuds (ou un arbitre `garbd`) pour éviter le *split-brain*.
4. Vérifier les ports : 3306, 4567 (réplication), 4568 (IST), 4444 (SST).

## Vérification

`wsrep_cluster_size` = nombre de nœuds attendu, tous en `Synced`, statut `Primary`.

## Escalader si

Deux nœuds démarrés chacun en bootstrap (deux clusters divergents) : arrêter, choisir la référence, resynchroniser l'autre ; risque de perte de données.
