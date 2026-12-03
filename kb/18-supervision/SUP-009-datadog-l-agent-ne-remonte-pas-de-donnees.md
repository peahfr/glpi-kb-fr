---
id: SUP-009
titre: "Datadog : l'agent ne remonte pas de données"
categorie: "Supervision et observabilité > Datadog"
niveau: N2
faq: false
mots_cles: [Datadog, datadog-agent, agent status, API key, site datadoghq.eu, proxy, intégration, host absent]
systemes: [Datadog Agent 7]
references: ["datadog-agent status", "datadog-agent flare"]
maj: 2026-12
---

## Symptômes

L'hôte n'apparaît pas dans Datadog, ou certaines intégrations (nginx, PostgreSQL) ne remontent pas de métriques.

## Diagnostic

```bash
sudo datadog-agent status          # clé API valide ? connexion ? état de chaque intégration (checks)
sudo datadog-agent configcheck     # configurations d'intégration chargées
sudo datadog-agent check nginx     # exécuter une intégration et voir l'erreur
journalctl -u datadog-agent -n 50
```

Kubernetes : `kubectl exec -n datadog <pod-agent> -- agent status`.

## Causes probables

- Clé API invalide ou **site** incorrect (`site: datadoghq.eu` pour la région Europe, au lieu de la valeur par défaut US).
- Proxy d'entreprise non configuré, flux sortants HTTPS bloqués.
- Intégration mal configurée (identifiants, URL de statut non activée dans nginx/Apache).
- Agent arrêté.

## Résolution

1. `/etc/datadog-agent/datadog.yaml` : `api_key`, `site`, et si besoin la section `proxy`. Redémarrer : `systemctl restart datadog-agent`.
2. Corriger le fichier de l'intégration dans `/etc/datadog-agent/conf.d/<integration>.d/conf.yaml`.
3. Autoriser les points de terminaison du site Datadog sur le pare-feu/proxy.
4. Pour le support Datadog : `datadog-agent flare` (archive de diagnostic).

## Vérification

`datadog-agent status` sans erreur et l'hôte visible dans l'*Infrastructure List* avec ses métriques.

## Escalader si

Coûts Datadog en hausse (nombre d'hôtes, métriques personnalisées, journaux) : revoir ce qui est collecté.
