---
id: AWS-005
titre: "Facture AWS en hausse : identifier et réduire les coûts"
categorie: "Amazon Web Services > Coûts"
niveau: N2
faq: false
mots_cles: [coûts AWS, Cost Explorer, AWS Budgets, NAT Gateway coût, EBS non attachés, snapshots, Savings Plans, transfert de données, FinOps]
systemes: [AWS Billing, Cost Explorer]
references: ["Cost Explorer", "AWS Budgets", "AWS Compute Optimizer"]
maj: 2026-12
---

## Symptômes

Facture mensuelle plus élevée que prévu ou alerte de budget.

## Diagnostic

1. **Cost Explorer** : regrouper par *Service*, puis *Type d'utilisation*, puis *Région* et *Tag* ; granularité quotidienne pour dater l'augmentation.
2. Suspects fréquents :
   - **NAT Gateway** (heures + Go traités : trafic vers S3/ECR qui devrait passer par des points de terminaison VPC) ;
   - volumes **EBS non attachés**, anciens instantanés, AMI orphelines ;
   - **Elastic IP** et adresses IPv4 publiques (facturées) ;
   - instances surdimensionnées ou oubliées dans d'autres régions ;
   - journaux CloudWatch sans rétention ;
   - transfert de données sortant.
3. **Compute Optimizer** et **Trusted Advisor** : recommandations de dimensionnement.

```bash
aws ec2 describe-volumes --filters Name=status,Values=available --query "Volumes[].{id:VolumeId,go:Size,az:AvailabilityZone}" --output table
```

## Résolution

1. Supprimer les ressources inutiles (après instantané si doute) ; définir une rétention sur les groupes de journaux CloudWatch.
2. Points de terminaison VPC de type passerelle pour S3/DynamoDB (gratuits) et d'interface pour ECR afin de réduire le trafic NAT.
3. Arrêt planifié des environnements hors production ; Savings Plans / instances réservées pour les charges stables ; instances Graviton si compatibles.
4. **AWS Budgets** avec alertes, et tags de répartition des coûts activés (propriétaire, projet).

## Vérification

Coût quotidien revenu au niveau attendu ; budgets et alertes en place.

## Escalader si

Ressources inconnues dans des régions inhabituelles : compromission probable (SEC-011).
