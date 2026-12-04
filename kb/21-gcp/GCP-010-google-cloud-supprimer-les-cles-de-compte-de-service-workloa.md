---
id: GCP-010
titre: "Google Cloud : supprimer les clés de compte de service (Workload Identity)"
categorie: "Google Cloud > Identités GCP"
niveau: N3
faq: false
mots_cles: [clé de compte de service, JSON, Workload Identity Federation, iam.disableServiceAccountKeyCreation, rotation, sécurité]
systemes: [Google Cloud IAM]
references: ["https://cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys", "https://cloud.google.com/iam/docs/workload-identity-federation"]
maj: 2026-12
---

## Symptômes

Des fichiers de clés JSON de comptes de service circulent (dépôts, postes, outils CI), ou un audit les signale comme risque majeur.

## Diagnostic

1. Lister les clés : `gcloud iam service-accounts keys list --iam-account=<compte>` (clés gérées par l'utilisateur, avec date de création).
2. Identifier où chaque clé est utilisée (journaux d'audit, *Recommender* et insights d'utilisation des clés).

## Résolution

1. Remplacer les clés par des mécanismes sans secret :
   - dans Google Cloud : compte de service attaché à la ressource (VM, Cloud Run, GKE avec Workload Identity) ;
   - depuis l'extérieur (GitHub Actions, GitLab, Azure, AWS, serveurs locaux) : **Workload Identity Federation** (CICD-014).
2. Supprimer les clés une fois remplacées ; désactiver d'abord pour vérifier qu'aucun usage ne casse.
3. Empêcher la création de nouvelles clés : contrainte d'organisation `iam.disableServiceAccountKeyCreation`, avec exceptions justifiées.
4. Clé exposée publiquement : la supprimer immédiatement (SEC-011).

## Vérification

Plus aucune clé gérée par l'utilisateur sur les comptes de service de production, et les applications fonctionnent.

## Escalader si

Outil tiers qui n'accepte qu'une clé JSON : limiter les droits du compte de service et planifier la rotation.
