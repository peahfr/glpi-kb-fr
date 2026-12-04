---
id: MSO-018
titre: "Outlook : un e-mail reste bloqué dans la boîte d'envoi"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: true
mots_cles: [Outlook, boîte d'envoi, message bloqué, pièce jointe trop volumineuse, mode hors connexion]
systemes: [Outlook Microsoft 365, Nouvel Outlook]
references: ["https://support.microsoft.com/outlook"]
maj: 2026-12
---

## Symptômes

Un message reste dans « Boîte d'envoi » et ne part pas.

## Diagnostic

1. Outlook est-il en **mode hors connexion** ? (mention en bas de la fenêtre, onglet *Envoi/Réception*).
2. La **pièce jointe** est-elle trop volumineuse ? (au-delà de la limite fixée par l'entreprise, souvent 25 à 35 Mo).
3. Le message a-t-il été ouvert pendant l'envoi (il est alors en italique et bloqué) ?

## Résolution

1. Désactiver *Travailler hors connexion* (onglet *Envoi/Réception*).
2. Pièce jointe volumineuse : supprimer le message de la boîte d'envoi, puis le recréer en insérant un **lien OneDrive** au lieu du fichier (MSO-026).
3. Message bloqué : passer en mode hors connexion, déplacer le message dans *Brouillons*, revenir en ligne, l'ouvrir et cliquer sur *Envoyer*.
4. Redémarrer Outlook.

## Vérification

Le message apparaît dans « Éléments envoyés ».

## Escalader si

Tous les messages restent bloqués : problème de connexion ou de profil Outlook (MSO-001, MSO-002).
