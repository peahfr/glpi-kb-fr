---
id: SEC-015
titre: "Attaque par pulvérisation de mots de passe (password spraying) sur Microsoft 365"
categorie: "Sécurité et réponse à incident > Compromission de compte"
niveau: N2
faq: false
mots_cles: [password spraying, pulvérisation de mots de passe, connexions échouées massives, AADSTS50126, verrouillage intelligent, authentification héritée]
systemes: [Microsoft Entra ID]
references: ["Entra > Journaux de connexion (échecs)", "Verrouillage intelligent Entra"]
maj: 2026-12
---

## Symptômes

Nombreux échecs de connexion (code **50126** : nom d'utilisateur ou mot de passe incorrect) sur **beaucoup de comptes différents**, avec peu de tentatives chacun, depuis quelques IP ou fournisseurs d'hébergement ; verrouillages Entra (code 50053).

## Diagnostic

1. Journaux de connexion Entra filtrés sur l'état *Échec* : regrouper par IP, pays, application cliente (protocoles hérités comme IMAP, POP, SMTP AUTH souvent ciblés car sans MFA).
2. Rechercher une **réussite** depuis les mêmes IP : un compte a-t-il cédé ?
3. Identity Protection : détections « Pulvérisation de mots de passe », utilisateurs à risque.

## Résolution

1. Comptes ayant une connexion réussie depuis les IP de l'attaque : appliquer SEC-002.
2. **Bloquer l'authentification héritée** (accès conditionnel), qui ne permet pas la MFA.
3. Exiger la MFA pour tous, idéalement résistante à l'hameçonnage ; bloquer les pays non utilisés si pertinent (ENTRA-002).
4. Liste de mots de passe interdits personnalisée (nom de l'entreprise, saisons, ville) avec Entra Password Protection.
5. Le **verrouillage intelligent** d'Entra limite déjà les essais : ne pas compter dessus seul.

## Vérification

Aucune connexion réussie depuis les sources de l'attaque ; authentification héritée bloquée dans les journaux.

## Escalader si

Compte à privilèges ciblé ou compromis : incident majeur.
