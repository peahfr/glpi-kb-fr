---
id: MSO-025
titre: "Outlook : une règle de messagerie ne fonctionne pas"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: true
mots_cles: [Outlook, règle, règle de messagerie, tri automatique, règle côté client, Outlook sur le web]
systemes: [Outlook Microsoft 365, Outlook sur le web]
references: ["https://support.microsoft.com/outlook"]
maj: 2026-12
---

## Symptômes

Les messages ne sont plus classés automatiquement dans le bon dossier, ou une règle ne s'applique que lorsque le PC est allumé.

## Diagnostic

1. Règle **côté serveur** (s'applique toujours) ou **côté client** (marquée « client uniquement », ne s'applique que quand Outlook est ouvert sur le PC) ? Les règles qui jouent un son, impriment ou utilisent certaines conditions sont côté client.
2. Une règle placée plus haut avec l'option « Arrêter le traitement des règles » empêche-t-elle les suivantes ?
3. Les conditions correspondent-elles (adresse exacte, mot dans l'objet) ?

## Résolution

1. Ouvrir *Fichier › Gérer les règles et alertes* (ou *Paramètres › Courrier › Règles* dans Outlook sur le web).
2. Réordonner les règles, retirer l'option « Arrêter le traitement » si elle bloque la suite.
3. Recréer la règle dans **Outlook sur le web** pour qu'elle soit côté serveur.
4. Exécuter la règle sur les messages existants (*Exécuter les règles maintenant*).

## Vérification

Un nouveau message correspondant est classé automatiquement, même Outlook fermé.

## Escalader si

Une règle inconnue transfère ou supprime des messages : possible compromission du compte (SEC-002).
