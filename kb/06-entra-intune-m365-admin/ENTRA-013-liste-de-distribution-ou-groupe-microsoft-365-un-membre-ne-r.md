---
id: ENTRA-013
titre: "Liste de distribution ou groupe Microsoft 365 : un membre ne reçoit pas les messages"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [liste de distribution, groupe Microsoft 365, abonnement, expéditeur externe, Get-DistributionGroupMember, Teams]
systemes: [Exchange Online, Microsoft 365]
references: ["https://learn.microsoft.com/exchange/recipients-in-exchange-online/manage-distribution-groups/manage-distribution-groups"]
maj: 2026-12
---

## Symptômes

Un collaborateur ne reçoit pas les messages envoyés à une liste (service, projet), ou les expéditeurs externes reçoivent un rejet.

## Diagnostic

1. Type de groupe : liste de distribution classique, groupe de sécurité à extension messagerie, ou **groupe Microsoft 365** (lié à Teams).
2. Membre bien présent : `Get-DistributionGroupMember "Compta"` ou `Get-UnifiedGroupLinks "Projet-X" -LinkType Members`.
3. Groupe Microsoft 365 : par défaut, les messages vont dans la **boîte du groupe**, pas forcément dans celle des membres (abonnement).
4. Expéditeurs externes : option « autoriser les expéditeurs externes » désactivée (`RequireSenderAuthenticationEnabled`).
5. Trace de message (ENTRA-006).

## Résolution

1. Ajouter le membre manquant.
2. Groupe Microsoft 365 : abonner le membre aux conversations, ou activer l'abonnement automatique des nouveaux membres (`Set-UnifiedGroup "Projet-X" -AutoSubscribeNewMembers`).
3. Autoriser les expéditeurs externes si le besoin est validé : `Set-DistributionGroup "Compta" -RequireSenderAuthenticationEnabled $false`.

## Vérification

Un message test arrive dans la boîte de réception du membre.

## Escalader si

Le groupe est synchronisé depuis l'AD local : les modifications se font dans l'AD (ENTRA-001).
