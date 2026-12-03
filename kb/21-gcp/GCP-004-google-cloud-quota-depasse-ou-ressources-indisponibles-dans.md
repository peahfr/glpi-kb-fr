---
id: GCP-004
titre: "Google Cloud : quota dépassé ou ressources indisponibles dans la zone"
categorie: "Google Cloud > Projets et quotas"
niveau: N2
faq: false
mots_cles: [quota GCP, QUOTA_EXCEEDED, ZONE_RESOURCE_POOL_EXHAUSTED, CPUS quota, demande d'augmentation, région]
systemes: [Google Cloud]
references: ["IAM et administration > Quotas et limites système"]
maj: 2026-12
---

## Symptômes

`Quota 'CPUS' exceeded. Limit: 24.0 in region europe-west9` ou `ZONE_RESOURCE_POOL_EXHAUSTED`.

## Diagnostic

- `QUOTA_EXCEEDED` : limite du projet (modifiable).
- `ZONE_RESOURCE_POOL_EXHAUSTED` / `…_WITH_DETAILS` : capacité de Google temporairement épuisée dans cette zone pour ce type de machine.

```bash
gcloud compute regions describe europe-west9 --format="table(quotas.metric,quotas.limit,quotas.usage)"
```

## Résolution

1. Quota : console **Quotas et limites système** > filtrer la métrique et la région > **Modifier les quotas** (justification). Anticiper avant les montées en charge.
2. Libérer : supprimer les VM, disques et IP inutilisés.
3. Capacité épuisée : autre zone de la région, autre type de machine, ou **réservations** pour les besoins critiques.
4. Tenir compte des quotas globaux (ex. GPU, adresses IP) en plus des quotas régionaux.

## Vérification

La création aboutit ; le nouveau quota est visible.

## Escalader si

Augmentation refusée : support Google Cloud avec le contexte de la demande.
