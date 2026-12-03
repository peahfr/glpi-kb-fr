---
id: UTIL-005
titre: "Nouveau téléphone : réenregistrer la double authentification (MFA)"
categorie: "Comptes et accès > Authentification multifacteur"
niveau: N1
faq: false
mots_cles: [MFA, Microsoft Authenticator, nouveau téléphone, double authentification, méthodes d'authentification, TAP]
systemes: [Microsoft Entra ID]
references: ["Centre d'administration Entra > Utilisateurs > Méthodes d'authentification"]
maj: 2026-12
---

## Symptômes

L'utilisateur a changé, perdu ou réinitialisé son téléphone et ne reçoit plus les notifications Microsoft Authenticator. Il est bloqué à l'étape « Approuver la demande de connexion ».

## Diagnostic

1. Vérifier l'identité de l'appelant (procédure renforcée : c'est une cible classique d'ingénierie sociale).
2. Dans le centre d'administration Microsoft Entra : **Utilisateurs** > l'utilisateur > **Méthodes d'authentification** : relever les méthodes enregistrées.
3. En cas de perte ou de vol du téléphone, traiter aussi comme un incident de sécurité (SEC-009).

## Résolution

1. Dans **Méthodes d'authentification**, cliquer sur **Exiger le réenregistrement de l'authentification multifacteur** (ou supprimer l'ancienne méthode Authenticator).
2. Si l'utilisateur n'a plus aucune méthode utilisable et que la fonction est activée, créer un **Temporary Access Pass** (code d'accès temporaire, durée courte, usage unique) et le communiquer par téléphone.
3. Guider l'utilisateur : https://aka.ms/mysecurityinfo > **Ajouter une méthode** > **Application d'authentification**, puis scanner le QR code avec Microsoft Authenticator sur le nouveau téléphone.
4. Conseiller d'ajouter une seconde méthode (numéro de téléphone ou clé FIDO2) pour éviter le blocage la prochaine fois.

## Vérification

L'utilisateur se connecte à Outlook Web en approuvant la notification sur le nouveau téléphone.

## Escalader si

L'option de réenregistrement est grisée (droits insuffisants : rôle « Administrateur de l'authentification » requis) ou une stratégie d'accès conditionnel bloque l'enregistrement : escalader en N2 (ENTRA-002).
