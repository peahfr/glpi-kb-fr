---
id: K8S-006
titre: "Nœud en état NotReady"
categorie: "Kubernetes > Nœuds"
niveau: N3
faq: false
mots_cles: [NotReady, kubelet, nœud, node conditions, containerd, CNI, PLEG, certificat kubelet]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/debug/debug-cluster/"]
maj: 2026-12
---

## Symptômes

`kubectl get nodes` affiche un nœud `NotReady` ; ses pods passent en `Unknown`/`Terminating` puis sont recréés ailleurs.

## Diagnostic

```bash
kubectl describe node <noeud>          # Conditions : MemoryPressure, DiskPressure, PIDPressure, Ready (message)
# Sur le nœud :
systemctl status kubelet containerd
journalctl -u kubelet -n 100 --no-pager
df -h ; free -h
```

## Causes probables

- **kubelet** arrêté ou en erreur (certificat expiré, configuration, swap activé selon la configuration).
- Runtime de conteneurs (containerd) arrêté.
- Plugin réseau (CNI) en erreur : `network plugin is not ready`.
- Disque ou mémoire saturés, nœud injoignable (réseau, VM arrêtée).

## Résolution

1. Redémarrer les composants : `systemctl restart containerd kubelet`.
2. Corriger la pression de ressources (nettoyer les images : `crictl rmi --prune`, journaux).
3. CNI : vérifier les pods du plugin réseau (`kubectl get pods -n kube-system -o wide | grep <noeud>`).
4. Certificats kubelet expirés : voir K8S-010.
5. Nœud irrécupérable : `kubectl drain <noeud> --ignore-daemonsets --delete-emptydir-data`, puis le remplacer (cluster managé : laisser le groupe de nœuds le recréer).

## Vérification

Le nœud repasse `Ready` et accepte de nouveau des pods.

## Escalader si

Plusieurs nœuds NotReady simultanément : problème de plan de contrôle, de réseau ou d'infrastructure sous-jacente.
