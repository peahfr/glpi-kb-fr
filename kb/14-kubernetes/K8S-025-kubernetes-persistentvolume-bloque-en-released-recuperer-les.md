---
id: K8S-025
titre: "Kubernetes : PersistentVolume bloqué en Released, récupérer les données"
categorie: "Kubernetes > Stockage"
niveau: N3
faq: false
mots_cles: [PersistentVolume, Released, Retain, claimRef, PVC supprimé, récupération données]
systemes: [Kubernetes]
references: ["https://kubernetes.io/docs/concepts/storage/persistent-volumes/#reclaiming"]
maj: 2026-12
---

## Symptômes

Un PVC a été supprimé (par erreur ou en recréant l'application) ; le PV associé reste en état `Released` et le nouveau PVC reste en `Pending`.

## Diagnostic

```bash
kubectl get pv
kubectl get pv <nom-pv> -o jsonpath='{.spec.persistentVolumeReclaimPolicy}{"\n"}{.spec.claimRef}{"\n"}'
```

- Politique `Retain` : les données sont **conservées** sur le stockage ; le PV garde une référence (`claimRef`) vers l'ancien PVC et refuse tout nouveau lien.
- Politique `Delete` : le volume et ses données sont supprimés avec le PVC (sauf instantané existant).

## Résolution

1. Rendre le PV de nouveau disponible en retirant l'ancienne référence :

```bash
kubectl patch pv <nom-pv> --type json -p '[{"op":"remove","path":"/spec/claimRef"}]'
```

Le PV passe en `Available`.

2. Créer le nouveau PVC en ciblant explicitement ce PV (`spec.volumeName: <nom-pv>`, même classe de stockage et taille compatible).
3. Pour les données importantes, définir `Retain` sur les classes de stockage ou les PV critiques, et prévoir des instantanés ou une sauvegarde (Velero).

## Vérification

Le PVC est `Bound` au PV d'origine et l'application retrouve ses données.

## Escalader si

Politique `Delete` et pas de sauvegarde : les données sont perdues côté Kubernetes ; vérifier les instantanés du stockage sous-jacent (cloud, baie).
