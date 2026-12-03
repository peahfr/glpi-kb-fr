---
id: SEC-001
titre: "Un utilisateur a cliqué sur un lien d'hameçonnage (phishing)"
categorie: "Sécurité et réponse à incident > Hameçonnage"
niveau: N1
faq: false
mots_cles: [phishing, hameçonnage, lien cliqué, faux site Microsoft, identifiants saisis, mail frauduleux, premiers gestes]
systemes: [Microsoft 365, Windows]
references: ["Signal Spam / cybermalveillance.gouv.fr"]
maj: 2026-12
---

## Symptômes

L'utilisateur appelle : « J'ai cliqué sur un lien dans un mail bizarre », « j'ai saisi mon mot de passe sur une page Microsoft qui n'en était pas une », ou « j'ai ouvert une pièce jointe ».

## Diagnostic

Remercier l'utilisateur d'avoir appelé (ne jamais le culpabiliser : un signalement rapide limite les dégâts). Lui poser ces questions :
1. A-t-il seulement **cliqué**, ou a-t-il **saisi des identifiants** ? Validé une demande MFA ?
2. A-t-il **ouvert une pièce jointe** ou téléchargé et lancé un fichier ?
3. Quand ? Depuis quel appareil ?
4. Récupérer le message (le faire signaler via le bouton **Signaler** d'Outlook, ou le transférer **en pièce jointe** au support).

## Résolution

**Clic seul, rien saisi ni téléchargé** : fermer la page, signaler le message, surveiller ; risque faible.

**Identifiants saisis ou MFA validée** — urgence :
1. Réinitialiser le mot de passe immédiatement (UTIL-003) et **révoquer les sessions** (ENTRA-011).
2. Escalader en N2 pour la vérification du compte (SEC-002).

**Pièce jointe ouverte / fichier exécuté** :
1. **Débrancher le poste du réseau** (câble et Wi-Fi), ne pas l'éteindre.
2. Escalader immédiatement (SEC-005).

Dans tous les cas : prévenir la sécurité pour bloquer l'expéditeur/l'URL et rechercher le même message chez les autres utilisateurs.

## Vérification

Mot de passe changé, sessions révoquées, message supprimé de toutes les boîtes, aucune activité suspecte constatée par le N2.

## Escalader si

Identifiants saisis, fichier exécuté, ou compte à privilèges concerné : escalade immédiate en N2/sécurité.
