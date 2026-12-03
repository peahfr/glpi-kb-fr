---
id: SEC-002
titre: "Compte Microsoft 365 compromis : endiguer et vérifier"
categorie: "Sécurité et réponse à incident > Compromission de compte"
niveau: N2
faq: false
mots_cles: [compte compromis, BEC, règle de transfert, règles de boîte malveillantes, OAuth consent, révoquer sessions, journal d'audit, connexion suspecte]
systemes: [Microsoft 365, Microsoft Entra ID, Exchange Online]
references: ["Get-InboxRule", "Search-UnifiedAuditLog", "Entra > Journaux de connexion"]
maj: 2026-12
---

## Symptômes

Connexions depuis un pays inhabituel, envoi massif de messages d'hameçonnage depuis le compte, destinataires qui reçoivent de fausses demandes de virement, alerte « Utilisateur à risque » ou message de non-remise 5.7.708 (ENTRA… envoi bloqué).

## Diagnostic

1. **Journaux de connexion** Entra de l'utilisateur sur 30 jours : IP, pays, application, appareil, MFA satisfaite ou non.
2. **Règles de boîte** créées par l'attaquant (transfert externe, déplacement vers « RSS » ou « Archive », suppression) :

```powershell
Get-InboxRule -Mailbox jdupont@entreprise.fr | Select Name, Enabled, ForwardTo, RedirectTo, DeleteMessage, MoveToFolder
Get-Mailbox jdupont@entreprise.fr | Select ForwardingSmtpAddress, DeliverToMailboxAndForward
```

3. Méthodes MFA ajoutées récemment, applications OAuth consenties (Entra > Applications d'entreprise > consentements de l'utilisateur).
4. Journal d'audit unifié (Purview) : accès aux boîtes (`MailItemsAccessed`), envois, téléchargements SharePoint.

## Résolution

1. **Endiguer** : bloquer la connexion et révoquer les sessions (ENTRA-011), réinitialiser le mot de passe (deux fois).
2. Supprimer les règles de transfert/redirection malveillantes et le transfert SMTP de boîte.
3. Supprimer les méthodes MFA ajoutées par l'attaquant et les consentements OAuth suspects.
4. Rechercher et purger les messages d'hameçonnage envoyés en interne (Explorer / Content Search).
5. Prévenir les destinataires externes concernés (fausses demandes de paiement) et la direction financière.
6. Remettre le compte en service, MFA résistante à l'hameçonnage si possible (FIDO2, Windows Hello).
7. Documenter la chronologie dans le ticket (horaires, IP, actions de l'attaquant).

## Vérification

Plus aucune connexion de l'attaquant, aucune règle suspecte, risque utilisateur remis à zéro.

## Escalader si

Fraude au virement, données sensibles consultées, ou plusieurs comptes touchés : cellule de crise, obligation éventuelle de notification (CNIL sous 72 h si données personnelles).
