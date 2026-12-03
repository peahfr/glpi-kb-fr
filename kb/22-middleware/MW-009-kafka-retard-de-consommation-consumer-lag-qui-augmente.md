---
id: MW-009
titre: "Kafka : retard de consommation (consumer lag) qui augmente"
categorie: "Middleware, cache et messagerie > Kafka"
niveau: N3
faq: false
mots_cles: [Kafka, consumer lag, kafka-consumer-groups, rééquilibrage, partitions, max.poll.interval.ms, consommateurs, offset]
systemes: [Apache Kafka 3.x/4.x]
references: ["kafka-consumer-groups.sh --describe"]
maj: 2026-12
---

## Symptômes

Les messages sont traités avec de plus en plus de retard ; tableau de bord de supervision montrant un *lag* croissant.

## Diagnostic

```bash
kafka-consumer-groups.sh --bootstrap-server kafka1:9092 --describe --group facturation
# colonnes : TOPIC, PARTITION, CURRENT-OFFSET, LOG-END-OFFSET, LAG, CONSUMER-ID
```

- Lag sur **toutes** les partitions → consommateurs trop lents ou pas assez nombreux.
- Lag sur **une** partition → partition « chaude » (clé de partitionnement déséquilibrée) ou consommateur bloqué.
- `CONSUMER-ID` vide → aucun consommateur actif sur la partition.
- Rééquilibrages fréquents dans les journaux des consommateurs (`Revoking previously assigned partitions`) → traitement plus long que `max.poll.interval.ms`, consommateurs exclus du groupe.

## Résolution

1. Augmenter le nombre d'instances consommatrices — **jusqu'au nombre de partitions** (au-delà, les instances supplémentaires restent inactives) ; augmenter le nombre de partitions si nécessaire (impact sur l'ordre des messages par clé).
2. Accélérer le traitement (traitement par lots, appels externes plus rapides) ou réduire `max.poll.records`.
3. Ajuster `max.poll.interval.ms` au temps de traitement réel d'un lot.
4. Partition chaude : revoir la clé de partitionnement.
5. Consommateur bloqué sur un message invalide (*poison pill*) : mécanisme de file d'erreurs (DLQ) côté application.

## Vérification

Le lag diminue puis se stabilise près de zéro.

## Escalader si

Brokers saturés (disque, réseau, réplication en retard) : dimensionnement du cluster Kafka.
