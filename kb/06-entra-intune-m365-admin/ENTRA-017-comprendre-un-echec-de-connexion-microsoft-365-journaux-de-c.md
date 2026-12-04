---
id: ENTRA-017
titre: "Comprendre un échec de connexion Microsoft 365 (journaux de connexion, codes AADSTS)"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Entra ID"
niveau: N2
faq: false
mots_cles: [AADSTS, journaux de connexion, sign-in logs, accès conditionnel, AADSTS50126, AADSTS53003, Entra ID]
systemes: [Microsoft Entra ID, Microsoft 365]
references: ["https://learn.microsoft.com/entra/identity-platform/reference-error-codes", "https://login.microsoftonline.com/error"]
maj: 2026-12
---

## Symptômes

Un utilisateur ne parvient pas à se connecter à Microsoft 365 ou à une application d'entreprise, avec un code d'erreur commençant par `AADSTS`.

## Diagnostic

Portail Entra › *Utilisateurs* › l'utilisateur › *Journaux de connexion* (ou *Surveillance › Journaux de connexion*) : ouvrir l'échec, onglets *Informations de base*, *Accès conditionnel*, *Détails d'authentification*.

| Code | Signification |
|---|---|
| `AADSTS50126` | identifiant ou mot de passe incorrect |
| `AADSTS50053` | compte verrouillé (trop de tentatives) |
| `AADSTS50057` | compte désactivé |
| `AADSTS50076` / `50074` | double authentification requise |
| `AADSTS53003` | bloqué par une stratégie d'accès conditionnel |
| `AADSTS53000` | appareil non conforme ou non géré exigé |
| `AADSTS50105` | utilisateur non affecté à l'application |
| `AADSTS65001` | consentement administrateur requis pour l'application |

Le détail d'un code s'obtient sur `https://login.microsoftonline.com/error?code=<code>`.

## Résolution

1. Mot de passe / verrouillage : UTIL-003, UTIL-019.
2. Accès conditionnel : l'onglet indique la stratégie qui bloque (lieu, appareil, application) ; voir ENTRA-002.
3. Appareil non conforme : ENTRA-004.
4. Application : affecter l'utilisateur ou un groupe dans *Applications d'entreprise*, ou accorder le consentement après validation.

## Vérification

La connexion suivante apparaît en « Réussite » dans les journaux.

## Escalader si

Des centaines d'échecs `50126` depuis des adresses inconnues : attaque probable (SEC-015).
