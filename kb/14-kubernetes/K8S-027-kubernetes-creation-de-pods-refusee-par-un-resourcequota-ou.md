---
id: K8S-027
titre: "Kubernetes : création de pods refusée par un ResourceQuota ou un LimitRange"
categorie: "Kubernetes > Ressources"
niveau: N2
faq: false
mots_cles: [ResourceQuota, LimitRange, exceeded quota, must specify limits, requests, namespace]
systemes: [Kubernetes]
references: ["https://kubernetes.io/docs/concepts/policy/resource-quotas/"]
maj: 2026-12
---

## Symptômes

Un déploiement ne crée aucun pod ; les événements indiquent « exceeded quota » ou « must specify limits.cpu ».

## Diagnostic

```bash
kubectl get events -n app --sort-by=.lastTimestamp | tail -20
kubectl describe resourcequota -n app
kubectl describe limitrange -n app
kubectl describe rs -n app
```

- **ResourceQuota** : plafond total du namespace (CPU, mémoire, nombre de pods, PVC) ; `Used` atteint `Hard`.
- Avec un quota sur CPU/mémoire, **chaque** conteneur doit déclarer ses `requests` / `limits` (sinon refus), sauf si un LimitRange fournit des valeurs par défaut.

## Résolution

1. Déclarer des `resources.requests` et `limits` réalistes dans le manifeste (y compris pour les conteneurs d'initialisation et les sidecars).
2. Libérer des ressources (anciens déploiements, ReplicaSets, jobs terminés).
3. Si le besoin est légitime, demander l'augmentation du quota à l'équipe plateforme.
4. Ajouter un LimitRange avec valeurs par défaut si l'équipe le souhaite.

## Vérification

Les pods sont créés et `kubectl describe resourcequota` reste sous les limites.

## Escalader si

Quotas systématiquement atteints : revoir le dimensionnement global du cluster.
