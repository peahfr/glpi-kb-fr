---
id: MW-012
titre: "RabbitMQ : alarme mémoire ou disque, les producteurs sont bloqués"
categorie: "Middleware, cache et messagerie > RabbitMQ"
niveau: N3
faq: false
mots_cles: [RabbitMQ, alarme mémoire, alarme disque, vm_memory_high_watermark, disk_free_limit, connection blocked]
systemes: [RabbitMQ 3.13 / 4.x]
references: ["https://www.rabbitmq.com/docs/alarms", "https://www.rabbitmq.com/docs/memory"]
maj: 2026-12
---

## Symptômes

Les applications ne peuvent plus publier de messages (connexions en état *blocked* ou *blocking*) ; l'interface de gestion affiche une alarme rouge.

## Diagnostic

```bash
rabbitmq-diagnostics alarms
rabbitmq-diagnostics memory_breakdown
df -h /var/lib/rabbitmq
```

- **Alarme mémoire** : la mémoire utilisée dépasse le seuil (`vm_memory_high_watermark`).
- **Alarme disque** : l'espace libre est sous `disk_free_limit`.
Dans les deux cas, RabbitMQ bloque les **producteurs** pour se protéger.

## Résolution

1. Faire baisser le volume : relancer les consommateurs (MW-011).
2. Libérer de l'espace disque ou agrandir le volume (LIN-006).
3. Ajuster les seuils dans `rabbitmq.conf` seulement si le serveur est correctement dimensionné, par exemple :

```ini
vm_memory_high_watermark.relative = 0.6
disk_free_limit.absolute = 5GB
```

4. Limiter la taille des files (`x-max-length` ou politique) pour les flux qui le permettent.

## Vérification

`rabbitmq-diagnostics alarms` n'affiche plus d'alarme et les producteurs publient à nouveau.

## Escalader si

Alarmes récurrentes : dimensionner le cluster ou revoir l'architecture (files de type *quorum* ou *stream* selon l'usage).
