---
id: AZ-002
titre: "Azure : « Operation could not be completed as it results in exceeding approved quota »"
categorie: "Microsoft Azure > Abonnements et gouvernance"
niveau: N2
faq: false
mots_cles: [quota Azure, QuotaExceeded, vCPU quota, famille de VM, demande d'augmentation, SkuNotAvailable, région]
systemes: [Azure Resource Manager]
references: ["az vm list-usage --location francecentral", "Portail > Quotas"]
maj: 2026-12
---

## Symptômes

Échec de création ou de redimensionnement : `QuotaExceeded` (vCPU de la famille ou de la région) ou `SkuNotAvailable`.

## Diagnostic

```bash
az vm list-usage --location francecentral -o table      # consommation vs limite par famille
az vm list-skus --location francecentral --size Standard_D4s --all -o table   # disponibilité / restrictions
```

## Résolution

1. **QuotaExceeded** : portail > **Quotas** > Calcul > famille et région concernées > **Demander une augmentation** (souvent traitée automatiquement en quelques minutes pour des valeurs raisonnables).
2. Libérer des vCPU : supprimer ou **désallouer** les VM inutiles (une VM arrêtée depuis le système mais non désallouée consomme toujours le quota et la facturation du calcul).
3. **SkuNotAvailable** : taille indisponible dans la région/zone pour l'abonnement ; choisir une autre taille, une autre zone, ou demander l'accès.
4. Dans Terraform/pipelines : prévoir la vérification des quotas avant les déploiements importants (montée en charge AKS).

## Vérification

Le déploiement aboutit ; `az vm list-usage` reflète la nouvelle limite.

## Escalader si

Demande refusée ou capacité régionale limitée : ouvrir une demande de support Azure.
