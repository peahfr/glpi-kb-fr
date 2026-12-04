---
id: MSO-019
titre: "Outlook : la recherche ne trouve pas des e-mails qui existent"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: true
mots_cles: [Outlook, recherche, indexation, résultats incomplets, Windows Search, e-mail introuvable]
systemes: [Outlook Microsoft 365, Windows 10, Windows 11]
references: ["https://support.microsoft.com/outlook"]
maj: 2026-12
---

## Symptômes

La recherche dans Outlook ne renvoie rien ou des résultats incomplets, alors que l'utilisateur sait que le message existe.

## Diagnostic

1. La recherche porte-t-elle sur le bon périmètre (« Dossier actif » au lieu de « Toutes les boîtes aux lettres ») ?
2. Message ancien : avec le mode Exchange mis en cache, seuls les messages des derniers mois sont stockés sur le PC ; les plus anciens se trouvent sur le serveur.
3. Outlook affiche-t-il « Les résultats de la recherche peuvent être incomplets, car les éléments sont encore en cours d'indexation » ?

## Résolution

1. Choisir le périmètre **Toutes les boîtes aux lettres** dans la barre de recherche.
2. Cliquer sur « Plus de résultats sur le serveur » en bas des résultats, ou rechercher dans Outlook sur le web.
3. Indexation : laisser le PC allumé et Outlook ouvert ; vérifier *Options d'indexation* (Panneau de configuration) que Outlook est inclus.
4. Indexation bloquée : *Options d'indexation › Avancé › Reconstruire* (peut durer plusieurs heures).

## Vérification

Une recherche sur un mot du message retrouve bien celui-ci.

## Escalader si

La recherche échoue aussi dans Outlook sur le web : le message a peut-être été supprimé (MSO-013).
