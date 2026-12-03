---
id: GCP-005
titre: "Google Cloud : facture en hausse, budgets et alertes"
categorie: "Google Cloud > Coûts"
niveau: N2
faq: false
mots_cles: [coûts GCP, budget, alerte budget, export facturation BigQuery, disques orphelins, IP statiques, recommandations, étiquettes]
systemes: [Google Cloud Billing]
references: ["Facturation > Rapports", "Recommender"]
maj: 2026-12
---

## Symptômes

Hausse inattendue des coûts d'un projet ou d'un compte de facturation.

## Diagnostic

1. **Facturation > Rapports** : regrouper par service, SKU, projet, puis par jour pour dater le changement.
2. **Export de la facturation vers BigQuery** pour une analyse fine (par étiquette, par ressource).
3. **Recommandations** (Active Assist) : VM inactives ou surdimensionnées, disques et IP non utilisés.
4. Suspects : disques persistants non attachés, IP externes réservées non utilisées, instantanés, journaux Cloud Logging volumineux, trafic sortant, NAT Cloud, ressources dans des régions inhabituelles.

```bash
gcloud compute disks list --filter="-users:*" --format="table(name,zone,sizeGb)"
gcloud compute addresses list --filter="status=RESERVED"
```

## Résolution

1. Supprimer les ressources orphelines, redimensionner, planifier l'arrêt des environnements hors production.
2. Remises sur engagement (CUD) pour les charges stables.
3. **Budgets** avec alertes (50/90/100 %), éventuellement action automatique via Pub/Sub.
4. **Étiquettes** (*labels*) obligatoires (équipe, environnement, centre de coût) pour attribuer les dépenses.

## Vérification

Coût quotidien revenu à la normale ; budgets et alertes en place.

## Escalader si

Ressources inconnues (minage) : compromission possible, traiter comme SEC-011.
