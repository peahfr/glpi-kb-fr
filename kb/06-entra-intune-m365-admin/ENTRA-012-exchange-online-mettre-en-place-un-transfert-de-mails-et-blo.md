---
id: ENTRA-012
titre: "Exchange Online : mettre en place un transfert de mails (et bloquer les transferts externes)"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [transfert, redirection, ForwardingSmtpAddress, transfert externe, stratégie anti-spam sortante, Exchange Online]
systemes: [Exchange Online, Microsoft Defender for Office 365]
references: ["https://learn.microsoft.com/defender-office-365/outbound-spam-policies-external-email-forwarding"]
maj: 2026-12
---

## Symptômes

Un manager demande que les messages d'une boîte soient transférés vers une autre adresse ; ou un transfert vers une adresse externe ne fonctionne pas.

## Diagnostic

1. Transfert configuré par l'administrateur : `Get-Mailbox jdupont | Select-Object ForwardingAddress, ForwardingSmtpAddress, DeliverToMailboxAndForward`.
2. Transfert configuré par l'utilisateur (règle Outlook) : `Get-InboxRule -Mailbox jdupont`.
3. Transfert externe bloqué : la **stratégie anti-spam sortante** de Defender (règles de transfert automatique) est par défaut en contrôle automatique, ce qui **désactive** les transferts externes.

## Résolution

1. Transfert interne (avec conservation d'une copie) :

```powershell
Set-Mailbox jdupont -ForwardingAddress "mdurand@entreprise.fr" -DeliverToMailboxAndForward $true
```

2. Transfert externe : uniquement s'il est validé (fuite de données possible) ; créer une stratégie anti-spam sortante dédiée qui autorise le transfert pour ce seul utilisateur, plutôt que de l'ouvrir à tous.
3. Retirer le transfert à la date prévue : `Set-Mailbox jdupont -ForwardingAddress $null -ForwardingSmtpAddress $null`.

## Vérification

Un message test arrive dans les deux boîtes, et la trace de message (ENTRA-006) montre le transfert.

## Escalader si

Transferts externes inconnus découverts sur des boîtes : signe de compromission (SEC-002).
