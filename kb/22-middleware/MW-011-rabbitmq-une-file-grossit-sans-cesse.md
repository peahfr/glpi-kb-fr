---
id: MW-011
titre: "RabbitMQ : une file grossit sans cesse"
categorie: "Middleware, cache et messagerie > RabbitMQ"
niveau: N2
faq: false
mots_cles: [RabbitMQ, file d'attente, messages en attente, consommateurs, prefetch, dead letter, rabbitmqctl]
systemes: [RabbitMQ 3.13 / 4.x]
references: ["https://www.rabbitmq.com/docs/monitoring"]
maj: 2026-12
---

## Symptômes

Le nombre de messages d'une file augmente continuellement ; les traitements prennent du retard.

## Diagnostic

```bash
rabbitmqctl list_queues name messages messages_ready messages_unacknowledged consumers
```

- `consumers` = 0 : plus aucun consommateur (application arrêtée, connexion perdue).
- `messages_unacknowledged` élevé : les consommateurs reçoivent mais n'acquittent pas (erreur de traitement, blocage).
- Débits de publication et de consommation : interface de gestion (onglet *Queues*).

## Résolution

1. Redémarrer ou augmenter le nombre de consommateurs (scaling de l'application).
2. Messages non acquittés : chercher l'erreur dans les journaux du consommateur ; un message qui échoue en boucle doit partir dans une file de messages morts (*dead letter exchange*) plutôt que d'être remis indéfiniment.
3. Ajuster le *prefetch* des consommateurs.
4. Ne purger une file qu'avec l'accord du métier (perte de messages).

## Vérification

`messages_ready` diminue et se stabilise près de zéro.

## Escalader si

La file a rempli la mémoire ou le disque du serveur : voir MW-012.
