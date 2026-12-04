---
id: K8S-024
titre: "Kubernetes (kubeadm) : mettre à niveau le cluster vers la version mineure suivante"
categorie: "Kubernetes > Exploitation du cluster"
niveau: N3
faq: false
mots_cles: [kubeadm upgrade, mise à niveau Kubernetes, version mineure, kubelet, drain, pkgs.k8s.io]
systemes: [Kubernetes (kubeadm), Debian, Ubuntu, RHEL]
references: ["https://kubernetes.io/docs/tasks/administer-cluster/kubeadm/kubeadm-upgrade/"]
maj: 2026-12
---

## Symptômes

La version de Kubernetes arrive en fin de support (environ 14 mois par version mineure) et doit être mise à niveau.

## Diagnostic

1. Versions : `kubectl version` et `kubectl get nodes`.
2. On ne saute **jamais** de version mineure (1.33 → 1.34 → 1.35).
3. API dépréciées utilisées par les manifestes ou les charts Helm (notes de version, outils de détection d'API obsolètes).
4. Les dépôts `pkgs.k8s.io` sont **séparés par version mineure** : il faut modifier l'URL du dépôt pour chaque montée de version.

## Résolution

1. Sauvegarder etcd (K8S-016).
2. **Premier plan de contrôle** :

```bash
apt-mark unhold kubeadm && apt-get update && apt-get install -y kubeadm='1.35.x-*' && apt-mark hold kubeadm
kubeadm upgrade plan
kubeadm upgrade apply v1.35.x
```

3. Autres plans de contrôle : `kubeadm upgrade node`.
4. Pour chaque nœud (plan de contrôle puis travailleurs) : `kubectl drain <nœud> --ignore-daemonsets --delete-emptydir-data`, mise à jour de `kubelet` et `kubectl`, `systemctl daemon-reload && systemctl restart kubelet`, puis `kubectl uncordon <nœud>` (K8S-020).
5. Mettre à jour les composants complémentaires (CNI, contrôleur Ingress, CSI) selon leur matrice de compatibilité.

## Vérification

`kubectl get nodes` affiche la nouvelle version sur tous les nœuds, tous `Ready`, et les applications fonctionnent.

## Escalader si

Le plan de contrôle ne redémarre pas après `upgrade apply` : restaurer etcd et les manifestes statiques sauvegardés par kubeadm.
