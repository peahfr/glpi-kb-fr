---
id: ENTRA-009
titre: "Convertir la boîte d'un collaborateur parti en boîte partagée"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [boîte partagée, convertir boîte, départ, Set-Mailbox -Type Shared, libérer licence, 50 Go]
systemes: [Exchange Online]
references: ["Set-Mailbox -Type Shared"]
maj: 2026-12
---

## Symptômes

Un collaborateur part : son manager doit continuer à accéder à ses e-mails sans conserver de licence.

## Diagnostic

1. Taille de la boîte : une boîte partagée **sans licence** est limitée à 50 Go et sans archive.
2. Le compte est-il sous **conservation légale** (litige) ? Dans ce cas, une licence reste nécessaire.

## Résolution

```powershell
Connect-ExchangeOnline
Set-Mailbox jdupont@entreprise.fr -Type Shared
Add-MailboxPermission jdupont@entreprise.fr -User manager@entreprise.fr -AccessRights FullAccess -AutoMapping $true
# Optionnel : réponse automatique et transfert
Set-MailboxAutoReplyConfiguration jdupont@entreprise.fr -AutoReplyState Enabled `
  -ExternalMessage "Jean Dupont a quitté l'entreprise. Contactez manager@entreprise.fr."
```

Puis, une fois la conversion confirmée (`Get-Mailbox jdupont@entreprise.fr | Select RecipientTypeDetails` → *SharedMailbox*), **retirer la licence** de l'utilisateur.

Pour un compte synchronisé : conserver le compte AD désactivé dans une OU synchronisée, sinon la boîte serait supprimée.

## Vérification

Le manager voit la boîte dans Outlook et la licence est libérée.

## Escalader si

Boîte de plus de 50 Go : conserver une licence Exchange Online Plan 2 ou archiver avant conversion.
