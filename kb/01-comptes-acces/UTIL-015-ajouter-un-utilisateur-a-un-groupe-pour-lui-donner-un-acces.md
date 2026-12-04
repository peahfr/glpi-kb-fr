---
id: UTIL-015
titre: "Ajouter un utilisateur à un groupe pour lui donner un accès"
categorie: "Comptes et accès > Comptes Active Directory"
niveau: N1
faq: false
mots_cles: [groupe AD, appartenance, droits d'accès, Add-ADGroupMember, Entra ID, demande d'accès]
systemes: [Active Directory, Microsoft Entra ID]
references: ["https://learn.microsoft.com/powershell/module/activedirectory/add-adgroupmember"]
maj: 2026-12
---

## Symptômes

Un utilisateur demande l'accès à un partage, une application ou une boîte partagée qui est gérée par un groupe.

## Diagnostic

1. Vérifier la **validation** : la demande doit être approuvée par le responsable de la ressource ou le manager (selon votre procédure).
2. Identifier le bon groupe (souvent indiqué dans la fiche de la ressource) et ce qu'il donne : lecture seule ou modification.
3. Vérifier l'appartenance actuelle : `Get-ADPrincipalGroupMembership jdupont | Select-Object Name`.

## Résolution

```powershell
Add-ADGroupMember -Identity "GG_Compta_Lecture" -Members jdupont
```

Pour un groupe cloud (Microsoft 365, Entra ID) : centre d'administration Microsoft 365 › *Équipes et groupes*, ou portail Entra › *Groupes*.

Indiquer à l'utilisateur qu'il doit **fermer puis rouvrir sa session** Windows (ou attendre la synchronisation pour les groupes cloud) pour que le nouveau droit s'applique.

## Vérification

Après reconnexion, l'utilisateur accède à la ressource ; `whoami /groups` affiche le groupe.

## Escalader si

Aucun groupe n'existe pour cette ressource et les droits sont donnés nominativement : signaler au N2 pour remettre en place une gestion par groupes.
