---
id: AZ-005
titre: "Facture Azure en forte hausse : trouver et maîtriser les coûts"
categorie: "Microsoft Azure > Coûts"
niveau: N2
faq: false
mots_cles: [coûts Azure, Cost Management, budget, alerte de coût, ressources orphelines, disques non attachés, réservations, FinOps]
systemes: [Microsoft Cost Management]
references: ["Cost Management > Analyse des coûts", "Azure Advisor > Coût"]
maj: 2026-12
---

## Symptômes

Hausse inattendue de la facture mensuelle ou alerte de budget.

## Diagnostic

1. **Cost Management > Analyse des coûts** : regrouper par *Service*, puis *Groupe de ressources*, puis *Ressource* ; vue quotidienne pour dater le changement.
2. **Azure Advisor > Coût** : recommandations (VM sous-utilisées, réservations).
3. Suspects classiques : VM arrêtées mais **non désallouées**, disques managés et IP publiques orphelins, instantanés anciens, Log Analytics qui ingère trop, passerelles (VPN, Application Gateway, NAT) oubliées, sorties de données (egress), environnements de test jamais supprimés, ressources créées par un attaquant (SEC-011).

```bash
az disk list --query "[?diskState=='Unattached'].{nom:name, rg:resourceGroup, go:diskSizeGb}" -o table
az network public-ip list --query "[?ipConfiguration==null].{nom:name, rg:resourceGroup}" -o table
```

## Résolution

1. Supprimer les ressources orphelines (après vérification) ; désallouer/planifier l'arrêt des VM hors production (*Arrêt automatique*, Azure Automation).
2. Redimensionner selon l'usage réel ; réservations ou *Savings Plans* pour les charges stables.
3. Log Analytics : réduire la collecte, utiliser les tables à moindre coût, rétention adaptée.
4. **Budgets** avec alertes par abonnement/groupe de ressources et **tags** obligatoires (propriétaire, centre de coût) pour attribuer les dépenses.

## Vérification

Courbe quotidienne revenue à la normale ; alertes de budget configurées.

## Escalader si

Dépenses inexpliquées dans des régions inhabituelles : suspicion de compromission (SEC-011).
