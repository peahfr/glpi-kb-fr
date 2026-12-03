---
id: MSO-014
titre: "Partager son calendrier ou donner une délégation"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: true
mots_cles: [partager calendrier, délégation, délégué, assistant, gérer agenda, autorisations calendrier]
systemes: [Outlook, Exchange Online]
references: ["Add-MailboxFolderPermission"]
maj: 2026-12
---

## Symptômes

Un collègue doit voir votre agenda, ou votre assistant(e) doit gérer vos rendez-vous à votre place.

## Diagnostic

Choisissez le niveau d'accès :
- **Peut voir quand je suis occupé(e)** : disponibilités seulement ;
- **Peut afficher tous les détails** : objets et lieux visibles ;
- **Peut modifier** : création et modification de rendez-vous ;
- **Délégué** : reçoit vos invitations et peut y répondre en votre nom.

## Résolution

1. Dans Outlook, allez dans le **Calendrier**.
2. Cliquez sur **Partager** (ou clic droit sur votre calendrier > **Partage et autorisations**).
3. Ajoutez la personne et choisissez le niveau d'accès, puis **Partager**.
4. Votre collègue reçoit un e-mail et clique sur **Accepter** : votre calendrier apparaît dans sa liste.

**Pour le support** :

```powershell
Add-MailboxFolderPermission "jdupont@entreprise.fr:\Calendrier" -User assistant@entreprise.fr -AccessRights Editor -SharingPermissionFlags Delegate
```

(Sur une boîte configurée en anglais, le dossier s'appelle `Calendar`.)

## Vérification

Votre collègue voit votre agenda dans sa liste « Calendriers partagés ».

## Escalader si

Le partage ne s'affiche pas après 1 heure : contactez le support.
