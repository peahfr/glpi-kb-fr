---
id: K8S-014
titre: "Sondes liveness / readiness / startup qui échouent"
categorie: "Kubernetes > Pods"
niveau: N3
faq: false
mots_cles: [liveness probe, readiness probe, startup probe, Unhealthy, probe failed, health check, 0/1 Ready]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/configure-pod-container/configure-liveness-readiness-startup-probes/"]
maj: 2026-12
---

## Symptômes

Pod `Running` mais `READY 0/1` (exclu du Service), ou redémarrages répétés avec l'événement `Liveness probe failed`.

## Diagnostic

```bash
kubectl describe pod <pod> -n <ns> | grep -E "Liveness|Readiness|Startup|Unhealthy" -A2
kubectl exec <pod> -n <ns> -- wget -qO- localhost:8080/healthz      # tester la sonde depuis le conteneur
```

## Rôle de chaque sonde

- **startupProbe** : laisse le temps au démarrage ; les autres sondes n'agissent qu'une fois qu'elle a réussi.
- **readinessProbe** : retire le pod du trafic quand il n'est pas prêt (sans le redémarrer).
- **livenessProbe** : redémarre le conteneur s'il est bloqué. Elle ne doit **pas** dépendre de services externes (sinon une panne de base de données redémarre toute l'application en boucle).

## Résolution

```yaml
startupProbe:
  httpGet: { path: /healthz, port: 8080 }
  failureThreshold: 30
  periodSeconds: 5           # jusqu'à 150 s pour démarrer
readinessProbe:
  httpGet: { path: /ready, port: 8080 }
  periodSeconds: 10
livenessProbe:
  httpGet: { path: /healthz, port: 8080 }
  periodSeconds: 20
  timeoutSeconds: 3
  failureThreshold: 3
```

- Vérifier chemin, port et schéma (HTTP/HTTPS) de la sonde.
- Augmenter `timeoutSeconds` si l'application répond lentement sous charge.

## Vérification

Pod `READY 1/1` et plus d'événements `Unhealthy`.

## Escalader si

Le point de terminaison de santé de l'application est absent ou peu fiable : à implémenter par les développeurs.
