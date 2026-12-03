---
id: MSO-012
titre: "Configurer un message d'absence (réponse automatique)"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: true
mots_cles: [message d'absence, réponse automatique, congés, absent du bureau, out of office]
systemes: [Outlook, Outlook sur le Web]
references: ["Set-MailboxAutoReplyConfiguration"]
maj: 2026-12
---

## Symptômes

Vous partez en congés et voulez prévenir automatiquement les personnes qui vous écrivent.

## Diagnostic

Choisissez si vous voulez un message différent pour vos collègues (« dans mon organisation ») et pour les contacts extérieurs.

## Résolution

**Dans Outlook classique** : Fichier > **Réponses automatiques** > « Envoyer des réponses automatiques » > cochez « Envoyer uniquement pendant cette plage horaire » et indiquez les dates. Rédigez le message dans l'onglet **Dans mon organisation** puis **En dehors de mon organisation**.

**Dans le nouvel Outlook ou Outlook sur le Web** : engrenage **Paramètres** > **Comptes** > **Réponses automatiques** > activez l'option, choisissez les dates, rédigez le message, puis **Enregistrer**.

Exemple de message : « Bonjour, je suis absent(e) jusqu'au 5 janvier inclus. Pour toute demande urgente, contactez Marie Martin (marie.martin@entreprise.fr). Bonne journée. »

**Pour le support (oubli d'un collaborateur absent)** :

```powershell
Set-MailboxAutoReplyConfiguration jdupont@entreprise.fr -AutoReplyState Scheduled `
  -StartTime "2026-12-20 18:00" -EndTime "2027-01-05 08:00" `
  -InternalMessage "Absent jusqu'au 5 janvier." -ExternalMessage "Absent jusqu'au 5 janvier."
```

## Vérification

Demandez à un collègue de vous écrire : il reçoit votre message d'absence.

## Escalader si

Le message ne part pas vers l'extérieur : le transfert externe peut être restreint par l'administrateur.
