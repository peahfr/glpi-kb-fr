---
id: K8S-016
titre: "Sauvegarder et restaurer etcd (cluster kubeadm)"
categorie: "Kubernetes > Plan de contrôle"
niveau: N3
faq: false
mots_cles: [etcd, sauvegarde etcd, etcdctl snapshot save, restauration etcd, Velero, plan de contrôle]
systemes: [Kubernetes kubeadm 1.28+]
references: ["https://kubernetes.io/docs/tasks/administer-cluster/configure-upgrade-etcd/"]
maj: 2026-12
---

## Symptômes

Besoin de protéger l'état du cluster (tous les objets Kubernetes) ou de le restaurer après une erreur majeure.

## Diagnostic

etcd contient l'état complet du cluster. Sur un cluster **managé** (AKS, EKS, GKE), etcd est géré par le fournisseur : sauvegarder les objets et volumes avec **Velero** et garder les manifestes dans Git.

## Résolution

**Sauvegarde** (sur un nœud du plan de contrôle) :

```bash
ETCDCTL_API=3 etcdctl snapshot save /sauvegardes/etcd-$(date +%F_%H%M).db \
  --endpoints=https://127.0.0.1:2379 \
  --cacert=/etc/kubernetes/pki/etcd/ca.crt \
  --cert=/etc/kubernetes/pki/etcd/server.crt \
  --key=/etc/kubernetes/pki/etcd/server.key
etcdutl snapshot status /sauvegardes/etcd-*.db -w table
```

Planifier (timer systemd), copier hors du cluster, chiffrer (le snapshot contient les Secrets).

**Restauration** (cluster mono-nœud de plan de contrôle, simplifié) :

```bash
mv /etc/kubernetes/manifests/etcd.yaml /tmp/        # arrêter etcd
etcdutl snapshot restore /sauvegardes/etcd-2026-12-01_0200.db --data-dir /var/lib/etcd-restaure
# modifier le hostPath du volume de données dans /tmp/etcd.yaml vers /var/lib/etcd-restaure
mv /tmp/etcd.yaml /etc/kubernetes/manifests/
```

En multi-nœuds, la restauration concerne tous les membres : suivre la procédure officielle.

## Vérification

`kubectl get all -A` reflète l'état à la date de la sauvegarde.

## Escalader si

Perte du quorum etcd sur un cluster de production : procédure de reprise à exécuter avec l'équipe plateforme.
