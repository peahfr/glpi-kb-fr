---
id: ENTRA-018
titre: "Microsoft 365 : l'utilisateur a perdu des données anciennes (rétention et sauvegarde)"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Rétention et sauvegarde"
niveau: N2
faq: false
mots_cles: [rétention, sauvegarde Microsoft 365, éléments récupérables, corbeille SharePoint, Purview, Microsoft 365 Backup]
systemes: [Exchange Online, SharePoint Online, OneDrive, Microsoft Purview]
references: ["https://learn.microsoft.com/purview/retention", "https://learn.microsoft.com/microsoft-365/backup/backup-overview"]
maj: 2026-12
---

## Symptômes

Un utilisateur cherche un e-mail ou un fichier supprimé il y a plusieurs mois ; les corbeilles sont vides.

## Diagnostic

Délais par défaut (sans configuration particulière) :
- **Exchange** : éléments supprimés récupérables pendant 14 jours (configurable jusqu'à 30) après la vidange de la corbeille ;
- **SharePoint / OneDrive** : corbeilles pendant 93 jours au total ;
- au-delà, la donnée n'est conservée que si une **stratégie de rétention** (Microsoft Purview), une conservation légale, ou une **sauvegarde** (Microsoft 365 Backup ou solution tierce) existe.

## Résolution

1. Dans les délais : restauration par l'utilisateur (MSO-013, POSTE-025) ou par l'administrateur (éléments récupérables, corbeille de second niveau).
2. Stratégie de rétention active : recherche par **eDiscovery** dans Purview (droits spécifiques requis, à tracer).
3. Sauvegarde tierce : restauration depuis l'outil de sauvegarde.
4. Pour l'avenir : définir une politique de rétention et une sauvegarde Microsoft 365. Microsoft assure la disponibilité du service, pas la conservation longue des données supprimées par erreur.

## Vérification

La donnée est restaurée, ou l'utilisateur est informé qu'elle est définitivement perdue, et une décision est prise sur la sauvegarde.

## Escalader si

Demande liée à un contentieux ou une enquête : passer par la procédure eDiscovery encadrée (juridique, DPO).
