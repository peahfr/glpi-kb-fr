---
id: ENTRA-016
titre: "Réinitialisation de mot de passe en libre-service : échec pour les comptes synchronisés"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Entra ID"
niveau: N3
faq: false
mots_cles: [SSPR, réinitialisation libre-service, password writeback, réécriture du mot de passe, Entra Connect, Cloud Sync]
systemes: [Microsoft Entra ID, Microsoft Entra Connect, Entra Cloud Sync, Active Directory]
references: ["https://learn.microsoft.com/entra/identity/authentication/tutorial-enable-sspr-writeback"]
maj: 2026-12
---

## Symptômes

Les utilisateurs synchronisés depuis l'AD local reçoivent une erreur en réinitialisant leur mot de passe sur la page Microsoft (UTIL-011), alors que les comptes cloud fonctionnent.

## Diagnostic

1. Portail Entra › *Réinitialisation du mot de passe* › *Intégration locale* : la **réécriture du mot de passe** (writeback) est-elle activée et l'agent est-il connecté ?
2. Serveur Entra Connect : option *Réécriture du mot de passe* cochée dans l'assistant ; journal d'événements *Application*, source `PasswordResetService`.
3. Droits du compte de connecteur AD sur les unités d'organisation : *Réinitialiser le mot de passe*, *Modifier le mot de passe*, écriture de `lockoutTime` et `pwdLastSet`.
4. Stratégie de mot de passe locale (le nouveau mot de passe respecte-t-il la complexité et l'âge minimal de l'AD ?).

## Résolution

1. Activer la réécriture dans Entra Connect (ou Cloud Sync) et dans le portail.
2. Accorder les droits manquants au compte de connecteur.
3. Vérifier que le serveur de synchronisation joint Microsoft en HTTPS sortant (pas de proxy bloquant).
4. Expliquer aux utilisateurs les exigences de complexité (UTIL-014).

## Vérification

Un utilisateur test réinitialise son mot de passe en ligne et ouvre ensuite sa session Windows avec.

## Escalader si

Les événements indiquent une erreur de connexion à Microsoft : vérifier la version d'Entra Connect (les anciennes versions ne sont plus supportées).
