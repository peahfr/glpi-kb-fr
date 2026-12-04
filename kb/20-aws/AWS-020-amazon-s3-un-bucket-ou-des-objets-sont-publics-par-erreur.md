---
id: AWS-020
titre: "Amazon S3 : un bucket ou des objets sont publics par erreur"
categorie: "Amazon Web Services > Stockage AWS"
niveau: N2
faq: false
mots_cles: [S3, bucket public, Block Public Access, fuite de données, politique de bucket, IAM Access Analyzer]
systemes: [Amazon S3]
references: ["https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html"]
maj: 2026-12
---

## Symptômes

Une alerte (Security Hub, Access Analyzer, signalement externe) indique qu'un bucket ou des objets S3 sont accessibles publiquement.

## Diagnostic

1. Console S3 : colonne *Accès* (« Public », « Les objets peuvent être publics »).
2. **IAM Access Analyzer** : liste des buckets partagés à l'extérieur du compte.
3. Politique du bucket et ACL : déclarations avec `"Principal": "*"`.

## Résolution

1. Bloquer immédiatement l'accès public au niveau du bucket, puis du **compte** si aucun bucket ne doit être public :

```bash
aws s3control put-public-access-block --account-id <id> \
  --public-access-block-configuration BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true
```

2. Si un site statique doit être public : le servir via CloudFront avec un accès d'origine restreint, et garder le bucket privé.
3. Évaluer l'exposition : journaux d'accès du bucket ou événements de données CloudTrail (AWS-014) pour savoir si des données ont été téléchargées.
4. Données sensibles exposées : incident de sécurité, information du DPO (obligations de notification possibles).

## Vérification

Access Analyzer ne signale plus d'accès public et un accès anonyme à un objet renvoie `AccessDenied`.

## Escalader si

Données personnelles exposées : procédure de violation de données avec le DPO.
