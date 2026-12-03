---
id: GCP-002
titre: "Google Cloud : « Permission denied » / « does not have permission »"
categorie: "Google Cloud > IAM"
niveau: N2
faq: false
mots_cles: [IAM GCP, PERMISSION_DENIED, rôle prédéfini, compte de service, Policy Troubleshooter, contrainte d'organisation, gcloud auth list]
systemes: [Google Cloud IAM]
references: ["gcloud auth list", "Policy Troubleshooter"]
maj: 2026-12
---

## Symptômes

`ERROR: (gcloud…) PERMISSION_DENIED: Permission 'compute.instances.create' denied on resource …` ou erreur 403 d'une API.

## Diagnostic

1. Identité active : `gcloud auth list` et `gcloud config list` (bon compte ? bon projet ?).
2. Applications : quel **compte de service** est utilisé (compte attaché à la VM/au service, Workload Identity sur GKE) ?
3. **Policy Troubleshooter** (IAM > Dépanneur de stratégies) : indique si la permission est accordée et par quelle liaison, ou ce qui la refuse (stratégie de refus, contrainte d'organisation).
4. L'**API** du service est-elle activée sur le projet (`gcloud services list --enabled`) ? Une API désactivée renvoie aussi des erreurs 403.

## Résolution

1. Accorder le **rôle prédéfini** le plus restreint au niveau le plus bas (ressource ou projet, plutôt que dossier/organisation) :

```bash
gcloud projects add-iam-policy-binding mon-projet \
  --member="serviceAccount:app@mon-projet.iam.gserviceaccount.com" --role="roles/storage.objectViewer"
```

2. Activer l'API : `gcloud services enable compute.googleapis.com`.
3. Éviter les rôles de base *Owner/Editor* et les clés de compte de service (préférer l'identité attachée, Workload Identity, la fédération OIDC pour la CI).
4. Contraintes d'organisation (régions, IP publiques, clés de compte de service interdites) : se conformer ou demander une exception.

## Vérification

L'action réussit ; Policy Troubleshooter indique la permission accordée.

## Escalader si

Rôle *Owner* ou droits au niveau organisation demandés : validation sécurité.
