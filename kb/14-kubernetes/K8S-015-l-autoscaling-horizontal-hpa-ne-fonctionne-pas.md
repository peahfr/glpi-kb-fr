---
id: K8S-015
titre: "L'autoscaling horizontal (HPA) ne fonctionne pas"
categorie: "Kubernetes > Ressources"
niveau: N3
faq: false
mots_cles: [HPA, HorizontalPodAutoscaler, metrics-server, unknown, FailedGetResourceMetric, autoscaling, kubectl top]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/"]
maj: 2026-12
---

## Symptômes

`kubectl get hpa` affiche `<unknown>/70%` dans la colonne TARGETS, ou le nombre de réplicas ne change jamais malgré la charge.

## Diagnostic

```bash
kubectl get hpa -n <ns>
kubectl describe hpa <hpa> -n <ns>                 # FailedGetResourceMetric ?
kubectl top pods -n <ns>                           # "Metrics API not available" = metrics-server absent
kubectl get apiservice v1beta1.metrics.k8s.io
```

## Causes probables

- **metrics-server** absent ou en erreur (souvent un problème de certificat kubelet : `--kubelet-insecure-tls` utilisé en lab seulement).
- Pods **sans `requests` CPU/mémoire** : le pourcentage ne peut pas être calculé.
- `maxReplicas` déjà atteint, ou cible jamais dépassée.

## Résolution

1. Installer/corriger metrics-server (journaux : `kubectl logs -n kube-system deploy/metrics-server`).
2. Définir des `requests` sur tous les conteneurs ciblés.
3. Exemple de HPA :

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata: { name: api, namespace: prod }
spec:
  scaleTargetRef: { apiVersion: apps/v1, kind: Deployment, name: api }
  minReplicas: 2
  maxReplicas: 10
  metrics:
    - type: Resource
      resource: { name: cpu, target: { type: Utilization, averageUtilization: 70 } }
```

4. Métriques métier (file d'attente, requêtes/s) : KEDA ou un adaptateur Prometheus.

## Vérification

`kubectl get hpa` affiche une valeur réelle (ex. `45%/70%`) et les réplicas évoluent avec la charge.

## Escalader si

Les nœuds ne suivent pas (pods Pending après scale-up) : autoscaler de cluster à configurer (K8S-003).
