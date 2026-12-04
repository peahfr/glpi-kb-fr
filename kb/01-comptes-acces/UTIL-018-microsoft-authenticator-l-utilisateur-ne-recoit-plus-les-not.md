---
id: UTIL-018
titre: "Microsoft Authenticator : l'utilisateur ne reçoit plus les notifications"
categorie: "Comptes et accès > Double authentification"
niveau: N1
faq: true
mots_cles: [Microsoft Authenticator, notification, MFA, double authentification, téléphone, code]
systemes: [Microsoft Entra ID, Microsoft Authenticator, iOS, Android]
references: ["https://support.microsoft.com/account-billing"]
maj: 2026-12
---

## Symptômes

Lors de la connexion à Microsoft 365, la demande d'approbation n'arrive pas sur le téléphone.

## Diagnostic

1. Le téléphone a-t-il Internet (Wi-Fi ou données mobiles) ?
2. Les notifications de l'application Authenticator sont-elles autorisées dans les réglages du téléphone ?
3. Le mode économie d'énergie ou « Ne pas déranger » est-il actif ?
4. Le téléphone a-t-il été changé ou restauré récemment ? (voir UTIL-005)

## Résolution

1. Ouvrir l'application Authenticator directement : la demande en attente s'affiche souvent à l'ouverture.
2. Sur l'écran de connexion, choisir « Je ne peux pas utiliser mon application Microsoft Authenticator pour l'instant » puis saisir le **code à usage unique** affiché dans l'application.
3. Autoriser les notifications de l'application et désactiver l'optimisation de batterie pour elle.
4. Vérifier l'heure automatique du téléphone (un décalage invalide les codes).

## Vérification

La prochaine connexion déclenche bien une notification.

## Escalader si

Nouveau téléphone ou application réinstallée : le support doit réinitialiser les méthodes d'authentification (UTIL-005).
