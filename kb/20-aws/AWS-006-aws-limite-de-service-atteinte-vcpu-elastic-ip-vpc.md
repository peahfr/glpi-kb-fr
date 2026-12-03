---
id: AWS-006
titre: "AWS : limite de service atteinte (vCPU, Elastic IP, VPC…)"
categorie: "Amazon Web Services > Comptes et organisation"
niveau: N2
faq: false
mots_cles: [Service Quotas, VcpuLimitExceeded, LimitExceeded, quota vCPU, Elastic IP limit, demande d'augmentation, InsufficientInstanceCapacity]
systemes: [AWS Service Quotas]
references: ["aws service-quotas list-service-quotas", "aws service-quotas request-service-quota-increase"]
maj: 2026-12
---

## Symptômes

`VcpuLimitExceeded: You have requested more vCPU capacity than your current vCPU limit`, `AddressLimitExceeded`, ou `InsufficientInstanceCapacity`.

## Diagnostic

- `…LimitExceeded` = **quota du compte** (modifiable).
- `InsufficientInstanceCapacity` = **capacité AWS** temporairement indisponible pour ce type dans cette zone (pas un quota).

```bash
aws service-quotas list-service-quotas --service-code ec2 \
  --query "Quotas[?contains(QuotaName,'On-Demand')].[QuotaName,Value]" --output table
```

## Résolution

1. Quota : **Service Quotas** > service > quota > **Demander une augmentation** (ou CLI `request-service-quota-increase`). Anticiper avant les montées en charge (EKS, campagnes).
2. Libérer : terminer les instances inutiles, libérer les Elastic IP non associées.
3. Capacité insuffisante : essayer une autre zone de disponibilité, un autre type d'instance (groupes mixtes dans les Auto Scaling groups), ou des réservations de capacité pour les besoins critiques.
4. Comptes AWS Organizations : modèle de quotas appliqué aux nouveaux comptes.

## Vérification

Le lancement aboutit ; la nouvelle valeur du quota est visible.

## Escalader si

Demande refusée ou très élevée : dossier auprès du support AWS avec justification.
