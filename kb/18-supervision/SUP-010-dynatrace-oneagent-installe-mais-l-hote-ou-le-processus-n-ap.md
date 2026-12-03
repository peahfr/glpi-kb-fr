---
id: SUP-010
titre: "Dynatrace : OneAgent installé mais l'hôte ou le processus n'apparaît pas"
categorie: "Supervision et observabilité > Dynatrace"
niveau: N2
faq: false
mots_cles: [Dynatrace, OneAgent, hôte absent, ActiveGate, oneagentctl, monitoring de processus, redémarrage du processus]
systemes: [Dynatrace SaaS/Managed, OneAgent]
references: ["oneagentctl --get-server", "Journaux OneAgent"]
maj: 2026-12
---

## Symptômes

L'hôte n'apparaît pas dans Dynatrace, ou il apparaît mais une application (Java, .NET, Node, PHP) n'est pas instrumentée (pas de traces).

## Diagnostic

```bash
/opt/dynatrace/oneagent/agent/tools/oneagentctl --get-server --get-tenant      # connexion configurée
systemctl status oneagent
ls /var/log/dynatrace/oneagent/                                                  # journaux de l'agent
```

- Flux HTTPS vers le tenant Dynatrace ou vers l'**ActiveGate** autorisé ?
- **Instrumentation profonde** : les processus démarrés **avant** l'installation de OneAgent doivent être **redémarrés** pour être instrumentés.
- Surveillance du processus désactivée par une règle, ou technologie non prise en charge/désactivée.

## Résolution

1. Corriger la connexion (proxy, ActiveGate) : `oneagentctl --set-server=… --set-tenant=… --set-tenant-token=… --restart-service` (paramètres fournis par la page de déploiement).
2. Redémarrer les applications à instrumenter dans une fenêtre adaptée.
3. Vérifier les règles de surveillance des processus et les paramètres de technologie dans la console.
4. Conteneurs/Kubernetes : déployer via l'opérateur Dynatrace plutôt qu'à la main.

## Vérification

L'hôte et ses processus apparaissent avec des métriques et des traces.

## Escalader si

Surcoût ou impact de performance de l'instrumentation : ajuster le périmètre avec l'équipe observabilité.
