---
id: MW-010
titre: "Kafka : les clients n'arrivent pas à se connecter (advertised.listeners)"
categorie: "Middleware, cache et messagerie > Kafka"
niveau: N3
faq: false
mots_cles: [Kafka connexion, advertised.listeners, listeners, Connection to node -1 could not be established, bootstrap, KRaft, Docker Kafka, SASL]
systemes: [Apache Kafka 3.x/4.x (KRaft)]
references: ["server.properties : listeners, advertised.listeners, listener.security.protocol.map"]
maj: 2026-12
---

## Symptômes

Le client se connecte au serveur d'amorçage puis échoue (`Connection to node 1 (kafka1.internal/172.18.0.5:9092) could not be established`), souvent depuis l'extérieur d'un réseau Docker/Kubernetes ou d'un autre réseau.

## Diagnostic

Le client contacte d'abord le *bootstrap server*, qui lui renvoie les adresses **annoncées** (`advertised.listeners`) des brokers. Si ces adresses ne sont pas joignables depuis le client (nom interne au conteneur, IP privée), la connexion échoue.

```bash
kafka-broker-api-versions.sh --bootstrap-server kafka1.entreprise.local:9093
grep -E "^(listeners|advertised.listeners|listener.security.protocol.map|inter.broker.listener.name)" /opt/kafka/config/server.properties
```

## Résolution

Déclarer un écouteur par type de réseau, chacun annonçant une adresse joignable par ses clients :

```
listeners=INTERNE://0.0.0.0:9092,EXTERNE://0.0.0.0:9093,CONTROLLER://0.0.0.0:9094
advertised.listeners=INTERNE://kafka1.internal:9092,EXTERNE://kafka1.entreprise.local:9093
listener.security.protocol.map=INTERNE:PLAINTEXT,EXTERNE:SASL_SSL,CONTROLLER:PLAINTEXT
inter.broker.listener.name=INTERNE
```

- L'écouteur exposé hors du réseau de confiance doit être chiffré et authentifié (`SASL_SSL`).
- Ouvrir les ports correspondants et vérifier la résolution DNS des noms annoncés côté client.
- Kubernetes : utiliser un opérateur (Strimzi) qui génère les écouteurs externes (LoadBalancer, NodePort, Ingress) correctement.

## Vérification

Un producteur et un consommateur de test fonctionnent depuis le réseau client (`kafka-console-producer.sh` / `kafka-console-consumer.sh`).

## Escalader si

Authentification SASL/ACL refusée : vérifier les comptes et ACL Kafka avec l'équipe qui administre le cluster.
