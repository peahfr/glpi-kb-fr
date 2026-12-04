---
id: UTIL-019
titre: "Connexion Microsoft 365 bloquée : « Votre compte a été bloqué » ou connexion à risque"
categorie: "Comptes et accès > Double authentification"
niveau: N2
faq: false
mots_cles: [compte bloqué, Entra ID Protection, connexion à risque, utilisateur à risque, AADSTS50053, sign-in blocked]
systemes: [Microsoft Entra ID, Microsoft 365]
references: ["https://learn.microsoft.com/entra/id-protection/"]
maj: 2026-12
---

## Symptômes

L'utilisateur voit « Votre compte a été bloqué », « Connexion bloquée », ou un code d'erreur `AADSTS50053` (trop de tentatives) lors de la connexion à Microsoft 365.

## Diagnostic

1. Portail Entra › *Utilisateurs* › l'utilisateur › *Journaux de connexion* : erreur, adresse IP, pays, application, stratégie appliquée (ENTRA-017).
2. *Protection › Utilisateurs à risque* : l'utilisateur est-il marqué à risque (fuite d'identifiants, connexion inhabituelle) ?
3. Compte désactivé (`Connexion bloquée` dans les propriétés) ?

## Causes probables

- Verrouillage intelligent après de nombreux échecs (parfois une attaque par pulvérisation, SEC-015).
- Risque élevé détecté : la stratégie d'accès conditionnel bloque ou exige un changement de mot de passe.
- Compte bloqué volontairement par un administrateur.

## Résolution

1. **Vérifier avec l'utilisateur** que les connexions récentes sont bien les siennes.
2. Si ce n'est pas lui : traiter comme une compromission (SEC-002).
3. Si c'est légitime : réinitialiser le mot de passe, puis *Confirmer que l'utilisateur est sûr* ou *Ignorer le risque* dans la page des utilisateurs à risque.
4. Verrouillage temporaire : attendre la fin du délai ou réinitialiser le mot de passe.

## Vérification

L'utilisateur se connecte, son niveau de risque est revenu à « aucun », et les connexions suivantes sont normales.

## Escalader si

Connexions depuis des pays inhabituels ou règles de transfert suspectes dans la boîte : incident de sécurité, SEC-002.
