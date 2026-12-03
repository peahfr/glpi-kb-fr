---
id: MW-008
titre: "Elasticsearch / OpenSearch : index passés en lecture seule (seuil de disque)"
categorie: "Middleware, cache et messagerie > Elasticsearch et OpenSearch"
niveau: N3
faq: false
mots_cles: [flood stage, read_only_allow_delete, watermark, disque plein Elasticsearch, cluster_block_exception, ILM, rétention]
systemes: [Elasticsearch 8.x, OpenSearch 2.x]
references: ["cluster.routing.allocation.disk.watermark.*", "Index Lifecycle Management / ISM"]
maj: 2026-12
---

## Symptômes

L'ingestion des journaux s'arrête ; erreurs `cluster_block_exception … index [x] blocked by: [TOO_MANY_REQUESTS/12/disk usage exceeded flood-stage watermark, index has read-only-allow-delete block]`.

## Diagnostic

```bash
curl -s -u elastic "https://localhost:9200/_cat/allocation?v"
curl -s -u elastic "https://localhost:9200/_cat/indices?v&s=store.size:desc" | head -20
```

Seuils par défaut : **low 85 %** (plus de nouveaux shards sur le nœud), **high 90 %** (déplacement de shards), **flood stage 95 %** (index en lecture seule).

## Résolution

1. Libérer de l'espace : supprimer les index anciens devenus inutiles (`DELETE /logs-2026.06.*`, après vérification), ou agrandir le disque / ajouter un nœud.
2. Sur les versions récentes, le blocage est levé automatiquement quand l'espace repasse sous le seuil ; sinon :

```bash
curl -s -u elastic -X PUT "https://localhost:9200/_all/_settings" -H 'Content-Type: application/json' \
  -d '{"index.blocks.read_only_allow_delete": null}'
```

3. Mettre en place une **politique de cycle de vie** (ILM sous Elasticsearch, ISM sous OpenSearch) : rotation (*rollover*), passage en nœuds moins coûteux, **suppression automatique** après la durée de rétention.
4. Superviser le disque des nœuds (SUP-005).

## Vérification

Ingestion reprise ; disque sous le seuil *low* ; politique de rétention active.

## Escalader si

Volume d'ingestion qui dépasse durablement la capacité : revoir le dimensionnement ou filtrer à la source (SUP-008).
