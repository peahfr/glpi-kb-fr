---
id: ENTRA-006
titre: "Exchange Online : suivre un message (message trace)"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Exchange Online"
niveau: N2
faq: false
mots_cles: [suivi des messages, message trace, Get-MessageTraceV2, mail non reçu, Exchange Online, delivered, failed, quarantined]
systemes: [Exchange Online]
references: ["Centre d'administration Exchange > Flux de courrier > Suivi des messages", "Get-MessageTraceV2"]
maj: 2026-12
---

## Symptômes

Un message n'est pas arrivé (ou n'est pas parti) et le N1 n'a rien trouvé chez l'utilisateur (MSO-005).

## Diagnostic

Centre d'administration Exchange > **Flux de courrier** > **Suivi des messages** > nouvelle recherche (expéditeur, destinataire, période).

En PowerShell (module ExchangeOnlineManagement) :

```powershell
Connect-ExchangeOnline
Get-MessageTraceV2 -RecipientAddress jdupont@entreprise.fr -StartDate (Get-Date).AddDays(-2) -EndDate (Get-Date) |
  Select Received, SenderAddress, Subject, Status
```

Pour le détail d'un message : `Get-MessageTraceDetailV2 -MessageTraceId <id> -RecipientAddress jdupont@entreprise.fr`.

## Interprétation

| Statut | Signification |
|---|---|
| Delivered | Remis dans la boîte : chercher côté utilisateur (règles, dossiers, suppression) |
| Quarantined | En quarantaine : libérer depuis https://security.microsoft.com/quarantine (ENTRA-007) |
| FilteredAsSpam | Remis dans Courrier indésirable |
| Failed | Échec : lire le détail (règle de transport, destinataire invalide) |
| Aucune trace | Le message n'est jamais arrivé chez Microsoft : problème côté expéditeur |

## Résolution

Agir selon le statut ; pour un expéditeur légitime systématiquement filtré, l'ajouter à la liste d'autorisation du locataire ou corriger sa configuration (ENTRA-008).

## Vérification

Le message est retrouvé et remis, ou l'expéditeur a l'information pour corriger de son côté.

## Escalader si

Messages bloqués par une règle de transport ou un connecteur : revue de configuration.
