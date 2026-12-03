---
id: K8S-020
titre: "Mettre un nœud en maintenance (cordon et drain)"
categorie: "Kubernetes > Nœuds"
niveau: N3
faq: false
mots_cles: [kubectl drain, cordon, uncordon, maintenance nœud, PodDisruptionBudget, cannot evict pod]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/administer-cluster/safely-drain-node/"]
maj: 2026-12
---

## Symptômes

Un nœud doit être redémarré, mis à jour ou remplacé sans interrompre les applications.

## Diagnostic

Vérifier que le cluster a assez de capacité pour accueillir les pods du nœud, et lister les PodDisruptionBudgets : `kubectl get pdb -A`.

## Résolution

```bash
kubectl cordon <noeud>                                   # plus de nouveaux pods
kubectl drain <noeud> --ignore-daemonsets --delete-emptydir-data --timeout=10m
# … maintenance (mises à jour, redémarrage) …
kubectl uncordon <noeud>
```

- `Cannot evict pod as it would violate the pod's disruption budget` : le PDB empêche l'éviction. Attendre que d'autres réplicas soient prêts, ou augmenter les réplicas ; ne pas supprimer le PDB à la légère.
- Pods sans contrôleur (créés à la main) : le drain refuse de les supprimer (`--force` les supprime définitivement).
- `--delete-emptydir-data` : les données des volumes `emptyDir` sont perdues (normal, elles sont temporaires).

Traiter les nœuds **un par un** et vérifier l'état des applications entre chaque.

## Vérification

`kubectl get nodes` : nœud `Ready` sans `SchedulingDisabled` après `uncordon` ; applications toujours disponibles pendant l'opération.

## Escalader si

Application avec un seul réplica : prévoir une interruption ou augmenter les réplicas avant la maintenance.
