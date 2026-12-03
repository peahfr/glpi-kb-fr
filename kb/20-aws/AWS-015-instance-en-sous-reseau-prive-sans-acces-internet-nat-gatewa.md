---
id: AWS-015
titre: "Instance en sous-réseau privé sans accès Internet (NAT Gateway, points de terminaison)"
categorie: "Amazon Web Services > Réseau et DNS"
niveau: N2
faq: false
mots_cles: [sous-réseau privé, NAT Gateway, pas d'internet EC2, yum update timeout, point de terminaison VPC, table de routage, Internet Gateway]
systemes: [Amazon VPC]
references: ["aws ec2 describe-route-tables"]
maj: 2026-12
---

## Symptômes

Depuis une instance sans IP publique : `dnf update`/`apt update` expirent, impossible de joindre des API externes ou S3.

## Diagnostic

```bash
aws ec2 describe-route-tables --filters Name=association.subnet-id,Values=subnet-0abc… \
  --query "RouteTables[].Routes[]" --output table
```

Un sous-réseau **privé** doit avoir une route `0.0.0.0/0` vers une **NAT Gateway** située dans un sous-réseau **public** (lui-même routé vers une Internet Gateway).

## Résolution

1. Créer (ou réutiliser) une NAT Gateway dans un sous-réseau public avec une Elastic IP, puis la route `0.0.0.0/0 → nat-…` dans la table du sous-réseau privé (une NAT par zone de disponibilité pour la résilience).
2. Vérifier la NACL et le groupe de sécurité en **sortie**.
3. Pour les services AWS, préférer les **points de terminaison VPC** : passerelle pour S3 et DynamoDB (gratuits), interface pour SSM, ECR, Secrets Manager… (réduit les coûts NAT, AWS-005, et le trafic ne sort pas sur Internet).
4. Dépôts de paquets : miroir interne ou proxy si la politique interdit l'accès Internet direct.

## Vérification

`curl -I https://deb.debian.org` répond depuis l'instance et les mises à jour fonctionnent.

## Escalader si

Exigence d'inspection du trafic sortant : architecture centralisée (AWS Network Firewall, proxy) à mettre en place.
