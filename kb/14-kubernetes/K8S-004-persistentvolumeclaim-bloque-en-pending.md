---
id: K8S-004
titre: "PersistentVolumeClaim bloqué en Pending"
categorie: "Kubernetes > Stockage"
niveau: N3
faq: false
mots_cles: [PVC Pending, StorageClass, provisioner, WaitForFirstConsumer, PersistentVolume, CSI, volume binding]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/storage/persistent-volumes/"]
maj: 2026-12
---

## Symptômes

`kubectl get pvc` affiche `Pending` ; le pod qui l'utilise reste lui aussi en `Pending`.

## Diagnostic

```bash
kubectl describe pvc <pvc> -n <ns>                 # Events : provisioning failed, waiting for first consumer…
kubectl get storageclass                           # une classe "(default)" existe-t-elle ?
kubectl get pods -n kube-system | grep -i csi      # pilote CSI en bonne santé ?
```

## Causes probables

- Aucune `storageClassName` indiquée et pas de StorageClass par défaut.
- `volumeBindingMode: WaitForFirstConsumer` : le PVC attend qu'un pod l'utilise (normal tant qu'aucun pod n'est planifié).
- Pilote CSI en erreur, quota du fournisseur atteint, zone de disponibilité incompatible avec le nœud.
- Volume statique : aucun PV libre ne correspond (taille, mode d'accès, classe).

## Résolution

1. Indiquer une StorageClass existante, ou en définir une par défaut :

```bash
kubectl patch storageclass <classe> -p '{"metadata":{"annotations":{"storageclass.kubernetes.io/is-default-class":"true"}}}'
```

2. Corriger le pilote CSI (journaux du contrôleur CSI) ou les droits du cluster sur le fournisseur de stockage.
3. Vérifier la compatibilité du mode d'accès (`ReadWriteMany` exige un stockage fichier : NFS, Azure Files, EFS).

## Vérification

`kubectl get pvc` affiche `Bound`.

## Escalader si

Stockage du fournisseur saturé ou en panne : incident de plateforme.
