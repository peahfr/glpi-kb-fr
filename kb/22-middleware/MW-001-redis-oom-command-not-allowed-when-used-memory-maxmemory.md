---
id: MW-001
titre: "Redis : « OOM command not allowed when used memory > maxmemory »"
categorie: "Middleware, cache et messagerie > Redis"
niveau: N3
faq: false
mots_cles: [Redis, OOM command not allowed, maxmemory, maxmemory-policy, éviction, allkeys-lru, INFO memory, TTL]
systemes: [Redis 7.x, Valkey]
references: ["redis-cli INFO memory", "redis-cli --bigkeys"]
maj: 2026-12
---

## Symptômes

Les écritures échouent avec `OOM command not allowed when used memory > 'maxmemory'` ; l'application perd ses sessions ou son cache.

## Diagnostic

```bash
redis-cli INFO memory | grep -E "used_memory_human|maxmemory_human|maxmemory_policy|mem_fragmentation_ratio"
redis-cli INFO stats | grep -E "evicted_keys|keyspace_hits|keyspace_misses"
redis-cli --bigkeys            # plus grosses clés par type (en heures creuses sur une grosse instance)
redis-cli INFO keyspace        # nombre de clés et clés avec expiration
```

## Causes probables

- Politique `noeviction` (par défaut) sur une instance utilisée comme **cache** : Redis refuse d'écrire au lieu d'évincer.
- Clés sans **TTL** qui s'accumulent indéfiniment.
- Quelques très grosses clés (listes, hashs) qui grossissent sans limite.

## Résolution

1. Instance de **cache** : politique d'éviction adaptée :

```bash
redis-cli CONFIG SET maxmemory-policy allkeys-lru     # ou volatile-lru si seules les clés à TTL sont évinçables
redis-cli CONFIG REWRITE                               # persiste dans redis.conf
```

2. Instance de **données** (files, sessions qu'on ne doit pas perdre) : ne pas évincer ; augmenter `maxmemory`/la RAM, ou séparer cache et données dans deux instances.
3. Corriger l'application : TTL sur les clés de cache, purge des grosses structures.
4. `maxmemory` à environ 70-80 % de la RAM disponible (marge pour la fragmentation et les sauvegardes RDB/AOF).

## Vérification

Plus d'erreur OOM ; `used_memory` stable sous `maxmemory`.

## Escalader si

Besoin de plus de capacité qu'un seul nœud : Redis Cluster ou service managé.
