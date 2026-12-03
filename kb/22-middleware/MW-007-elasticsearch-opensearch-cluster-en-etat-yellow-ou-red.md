---
id: MW-007
titre: "Elasticsearch / OpenSearch : cluster en état yellow ou red"
categorie: "Middleware, cache et messagerie > Elasticsearch et OpenSearch"
niveau: N3
faq: false
mots_cles: [Elasticsearch, OpenSearch, cluster yellow, cluster red, unassigned shards, allocation explain, réplicas, shards]
systemes: [Elasticsearch 8.x, OpenSearch 2.x]
references: ["GET _cluster/health", "GET _cluster/allocation/explain"]
maj: 2026-12
---

## Symptômes

Kibana/OpenSearch Dashboards ou la supervision indiquent un cluster **yellow** (réplicas non alloués) ou **red** (shards primaires non alloués : données inaccessibles).

## Diagnostic

```bash
curl -s -u elastic "https://localhost:9200/_cluster/health?pretty"
curl -s -u elastic "https://localhost:9200/_cat/shards?v&h=index,shard,prirep,state,unassigned.reason" | grep -v STARTED
curl -s -u elastic "https://localhost:9200/_cluster/allocation/explain?pretty"
curl -s -u elastic "https://localhost:9200/_cat/allocation?v"          # disque par nœud
```

L'explication d'allocation donne la raison exacte.

## Causes probables

- **Yellow sur un cluster à un seul nœud** : normal si les index ont des réplicas (un réplica ne peut pas être sur le même nœud que son primaire).
- Nœud perdu (arrêté, réseau) : ses shards sont en attente de réallocation.
- **Seuils de disque** atteints (MW-008).
- Trop de shards par nœud, ou allocation filtrée par des attributs.

## Résolution

1. Cluster mono-nœud : `number_of_replicas: 0` sur les index (et dans les modèles d'index) :

```bash
curl -s -u elastic -X PUT "https://localhost:9200/mon-index/_settings" -H 'Content-Type: application/json' \
  -d '{"index":{"number_of_replicas":0}}'
```

2. Rétablir le nœud manquant ; les shards se réallouent automatiquement.
3. Libérer de l'espace disque (MW-008).
4. Shards bloqués après plusieurs échecs d'allocation : `POST _cluster/reroute?retry_failed=true`.
5. Red sans possibilité de récupérer le nœud : restauration depuis un **snapshot** (prévoir des snapshots réguliers vers un dépôt externe).

## Vérification

`_cluster/health` renvoie **green** (ou yellow attendu et documenté sur un mono-nœud).

## Escalader si

Shards primaires perdus sans snapshot : perte de données à évaluer avec les propriétaires des index.
