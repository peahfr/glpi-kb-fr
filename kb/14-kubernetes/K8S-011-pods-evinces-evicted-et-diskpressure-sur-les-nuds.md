---
id: K8S-011
titre: "Pods évincés (Evicted) et DiskPressure sur les nœuds"
categorie: "Kubernetes > Ressources"
niveau: N3
faq: false
mots_cles: [Evicted, DiskPressure, MemoryPressure, éviction, ephemeral-storage, images, emptyDir]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/scheduling-eviction/node-pressure-eviction/"]
maj: 2026-12
---

## Symptômes

Nombreux pods en état `Evicted` ; message `The node was low on resource: ephemeral-storage` ou `memory`.

## Diagnostic

```bash
kubectl get pods -A --field-selector=status.phase=Failed | grep Evicted
kubectl describe node <noeud> | grep -A6 Conditions
# Sur le nœud :
df -h /var/lib/containerd /var/log
crictl images | wc -l
```

## Causes probables

- Images accumulées sur le nœud, journaux des conteneurs volumineux.
- Pods qui écrivent beaucoup dans leur système de fichiers ou un `emptyDir`.
- Mémoire du nœud saturée par des pods sans limites.

## Résolution

1. Nettoyer les pods évincés : `kubectl delete pods -A --field-selector=status.phase=Failed`.
2. Libérer de l'espace sur le nœud : `crictl rmi --prune`, rotation des journaux.
3. Déclarer et limiter le stockage éphémère :

```yaml
resources:
  requests: { ephemeral-storage: "1Gi" }
  limits:   { ephemeral-storage: "2Gi" }
```

4. Mettre des `requests`/`limits` mémoire sur tous les pods (LimitRange par namespace).
5. Disques de nœuds plus grands si l'usage est légitime.

## Vérification

Plus de condition `DiskPressure`/`MemoryPressure` et plus de nouvelles évictions.

## Escalader si

Évictions massives répétées : revoir le dimensionnement des nœuds.
