---
id: GCP-007
titre: "Google Cloud Storage : accès refusé (403) à un bucket"
categorie: "Google Cloud > Stockage GCP"
niveau: N2
faq: false
mots_cles: [Cloud Storage, 403, accès refusé, IAM, storage.objectViewer, accès uniforme, prévention de l'accès public]
systemes: [Google Cloud Storage]
references: ["https://cloud.google.com/storage/docs/troubleshooting"]
maj: 2026-12
---

## Symptômes

`gcloud storage cp` ou une application renvoie « 403 ... does not have storage.objects.get access ».

## Diagnostic

1. Identité utilisée : `gcloud auth list` (utilisateur ou compte de service actif).
2. Rôles IAM sur le bucket : `gcloud storage buckets get-iam-policy gs://<bucket>`.
3. Mode d'accès du bucket : **accès uniforme au niveau du bucket** (seul IAM compte, les ACL d'objets sont ignorées) ou ACL précises.
4. Contraintes d'organisation (prévention de l'accès public, VPC Service Controls).

## Résolution

1. Attribuer le rôle minimal sur le bucket (et non sur tout le projet) :

```bash
gcloud storage buckets add-iam-policy-binding gs://<bucket> \
  --member=serviceAccount:app@<projet>.iam.gserviceaccount.com --role=roles/storage.objectViewer
```

(`roles/storage.objectAdmin` pour écrire.)

2. Activer l'accès uniforme pour simplifier la gestion des droits.
3. VPC Service Controls : la requête doit venir du périmètre autorisé.

## Vérification

`gcloud storage ls gs://<bucket>` fonctionne avec l'identité de l'application.

## Escalader si

Demande de rendre un bucket public : passer par une revue sécurité (et la contrainte d'organisation de prévention de l'accès public).
