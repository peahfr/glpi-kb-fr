---
id: K8S-003
titre: "Pod bloqué en Pending"
categorie: "Kubernetes > Ordonnancement"
niveau: N3
faq: false
mots_cles: [Pending, FailedScheduling, Insufficient cpu, Insufficient memory, taints, tolerations, nodeSelector, affinity]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/scheduling-eviction/"]
maj: 2026-12
---

## Symptômes

Le pod reste en `Pending` sans jamais démarrer.

## Diagnostic

```bash
kubectl describe pod <pod> -n <ns> | sed -n '/Events/,$p'
# ex. : 0/5 nodes are available: 3 Insufficient memory, 2 node(s) had untolerated taint {dedicated: gpu}
kubectl describe nodes | grep -A8 "Allocated resources"
kubectl get nodes -o custom-columns=NAME:.metadata.name,TAINTS:.spec.taints
```

## Causes probables

- **Ressources demandées** (`requests`) supérieures à ce qui reste sur les nœuds (ce sont les *requests* qui comptent, pas la consommation réelle).
- Taints sur les nœuds sans tolération correspondante.
- `nodeSelector` / affinité qui ne correspond à aucun nœud ; anti-affinité impossible à satisfaire.
- PVC non lié (K8S-004), quota de namespace atteint.

## Résolution

1. Ajuster les `requests` à la consommation réelle (mesurée avec `kubectl top pod`), ou ajouter des nœuds (autoscaler de cluster).
2. Ajouter la tolération adaptée ou corriger le sélecteur de nœud.
3. Vérifier les quotas : `kubectl describe resourcequota -n <ns>`.
4. Libérer de la capacité : pods abandonnés, réplicas surdimensionnés.

## Vérification

Le pod est planifié (`kubectl get pod -o wide` affiche un nœud) puis passe en `Running`.

## Escalader si

Cluster structurellement saturé : planification de capacité.
