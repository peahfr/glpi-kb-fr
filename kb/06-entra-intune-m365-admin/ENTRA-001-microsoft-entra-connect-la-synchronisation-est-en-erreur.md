---
id: ENTRA-001
titre: "Microsoft Entra Connect : la synchronisation est en erreur"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Entra Connect"
niveau: N2
faq: false
mots_cles: [Entra Connect, Azure AD Connect, synchronisation, Start-ADSyncSyncCycle, attribut en double, proxyAddresses, export error]
systemes: [Microsoft Entra Connect Sync, Windows Server]
references: ["Get-ADSyncScheduler", "Synchronization Service Manager (miisclient.exe)"]
maj: 2026-12
---

## Symptômes

Un utilisateur créé dans l'AD n'apparaît pas dans Microsoft 365, des modifications ne remontent pas, alerte « Erreurs de synchronisation » dans le centre d'administration.

## Diagnostic

Sur le serveur Entra Connect :

```powershell
Import-Module ADSync
Get-ADSyncScheduler                 # SyncCycleEnabled, NextSyncCycleStartTimeInUTC
Get-ADSyncConnectorRunStatus
```

Ouvrir **Synchronization Service Manager** (`miisclient.exe`) > onglet *Operations* : repérer les étapes en *completed-*-errors* et cliquer sur l'objet en erreur.

## Causes probables

- **Attribut en double** : UPN ou `proxyAddresses` déjà utilisé par un autre objet (erreur *AttributeValueMustBeUnique*).
- Objet hors du périmètre de synchronisation (OU non sélectionnée).
- Compte du connecteur AD au mot de passe expiré, ou serveur Entra Connect non mis à jour (version plus prise en charge).

## Résolution

1. Corriger le doublon dans l'AD (ou supprimer l'objet cloud en conflit), puis forcer :

```powershell
Start-ADSyncSyncCycle -PolicyType Delta
```

2. Ajouter l'OU au périmètre : assistant Entra Connect > *Personnaliser les options de synchronisation* > filtrage des domaines et des OU, puis `Start-ADSyncSyncCycle -PolicyType Initial`.
3. Mettre à jour Entra Connect vers la dernière version et vérifier que le planificateur est actif (`Set-ADSyncScheduler -SyncCycleEnabled $true`).

## Vérification

Le cycle se termine en *success* et l'objet apparaît dans Entra ID avec *Synchronisé depuis l'AD local : Oui*.

## Escalader si

Erreurs massives après une modification d'UPN ou de domaine : correspondance d'identités (soft/hard match) à analyser en N3.
