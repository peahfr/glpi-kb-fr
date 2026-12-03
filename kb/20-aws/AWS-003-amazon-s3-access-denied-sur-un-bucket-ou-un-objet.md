---
id: AWS-003
titre: "Amazon S3 : « Access Denied » sur un bucket ou un objet"
categorie: "Amazon Web Services > S3"
niveau: N2
faq: false
mots_cles: [S3, Access Denied, 403, bucket policy, Block Public Access, Object Ownership, KMS, VPC endpoint policy]
systemes: [Amazon S3]
references: ["aws s3api get-bucket-policy", "aws s3api get-public-access-block"]
maj: 2026-12
---

## Symptômes

`An error occurred (AccessDenied) when calling the GetObject operation: Access Denied`.

## Diagnostic

1. Identité réelle : `aws sts get-caller-identity`.
2. Politique IAM de l'identité (s3:GetObject sur `arn:aws:s3:::bucket/*`, et s3:ListBucket sur `arn:aws:s3:::bucket` sans `/*`).
3. **Politique de bucket** : refus explicite (conditions `aws:SourceVpce`, `aws:SecureTransport`, IP) ?
4. **Chiffrement KMS** : l'identité a-t-elle `kms:Decrypt` sur la clé (et la politique de clé l'autorise-t-elle) ?
5. Objet déposé par un **autre compte** : propriété de l'objet (*Object Ownership* : préférer *Bucket owner enforced*, ACL désactivées).
6. Accès via un **point de terminaison VPC** : sa politique peut restreindre.
7. Accès public attendu ? **Block Public Access** (compte et bucket) l'empêche, volontairement.

## Résolution

1. Corriger la politique IAM ou de bucket selon le niveau qui bloque (CloudTrail data events ou message détaillé pour confirmer).
2. Ajouter les droits KMS nécessaires.
3. Désactiver les ACL (*Bucket owner enforced*) pour les échanges entre comptes.
4. Contenu public : servir via **CloudFront** avec accès d'origine contrôlé (OAC) plutôt que rendre le bucket public.

## Vérification

`aws s3 cp s3://bucket/objet .` réussit avec l'identité concernée.

## Escalader si

Bucket contenant des données sensibles à ouvrir à un tiers : revue sécurité.
