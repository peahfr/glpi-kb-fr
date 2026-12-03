---
id: MSO-007
titre: "Ajouter une boîte partagée dans Outlook"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [boîte partagée, shared mailbox, ajouter boîte, Accès total, Envoyer en tant que, mappage automatique]
systemes: [Exchange Online, Outlook]
references: ["Add-MailboxPermission", "Add-RecipientPermission"]
maj: 2026-12
---

## Symptômes

L'utilisateur doit consulter ou envoyer depuis une boîte partagée (ex. contact@, compta@) qui n'apparaît pas dans Outlook.

## Diagnostic

1. Vérifier que l'accès est validé par le responsable de la boîte.
2. Vérifier les droits existants (N2 ou N1 avec délégation) :

```powershell
Get-MailboxPermission compta@entreprise.fr | Where-Object { $_.User -like "*@*" }
Get-RecipientPermission compta@entreprise.fr
```

## Résolution

1. Donner les droits :

```powershell
Add-MailboxPermission compta@entreprise.fr -User jdupont@entreprise.fr -AccessRights FullAccess -AutoMapping $true
Add-RecipientPermission compta@entreprise.fr -Trustee jdupont@entreprise.fr -AccessRights SendAs -Confirm:$false
```

2. Avec le **mappage automatique**, la boîte apparaît seule dans Outlook en 30 à 60 minutes (redémarrer Outlook).
3. Sinon, ajout manuel : Fichier > Paramètres du compte > le compte > Modifier > Plus de paramètres > **Avancé** > Ouvrir ces boîtes aux lettres supplémentaires > Ajouter.
4. Outlook Web : clic droit sur **Dossiers** > **Ajouter un dossier partagé ou une boîte aux lettres**.
5. Pour envoyer : dans un nouveau message, afficher le champ **De** (Options > De) et choisir l'adresse partagée.
6. Pour que les messages envoyés restent dans la boîte partagée : `Set-Mailbox compta@entreprise.fr -MessageCopyForSentAsEnabled $true`.

## Vérification

La boîte apparaît dans le volet de gauche et un envoi test depuis l'adresse partagée arrive bien.

## Escalader si

Erreur « Vous n'avez pas l'autorisation d'envoyer » après 1 heure : vérifier la propagation des droits (N2).
