---
id: POSTE-028
titre: "Préparer le poste d'un nouvel arrivant (check-list N1)"
categorie: "Poste de travail Windows > Gestion de parc"
niveau: N1
faq: false
mots_cles: [nouvel arrivant, préparation poste, onboarding, Autopilot, check-list, inventaire]
systemes: [Windows 11, Intune, GLPI]
references: ["https://learn.microsoft.com/autopilot/"]
maj: 2026-12
---

## Symptômes

Un collaborateur arrive bientôt et son poste doit être prêt le premier jour.

## Diagnostic

Prérequis : la demande d'arrivée est validée et le compte est créé (UTIL-006). Informations nécessaires : date d'arrivée, service, logiciels métier, matériel (portable, écran, casque, téléphone).

## Résolution

1. **Matériel** : attribuer un poste dans l'inventaire (GLPI : associer l'ordinateur à l'utilisateur), vérifier l'état et les accessoires.
2. **Installation** : Autopilot ou image standard ; contrôler que le poste est chiffré (BitLocker) et conforme (ENTRA-004).
3. **Logiciels** : vérifier que les applications métier demandées sont installées ou disponibles dans le Portail d'entreprise (POSTE-019).
4. **Premier jour** : accompagner la première connexion, l'enregistrement de la double authentification (UTIL-005), la configuration d'Outlook, Teams et OneDrive, l'imprimante (IMP-003).
5. Remettre la charte informatique et les contacts du support.

## Vérification

Le collaborateur ouvre sa session, reçoit ses e-mails, accède à ses dossiers et imprime ; le poste est rattaché à lui dans l'inventaire.

## Escalader si

Le compte ou les licences ne sont pas prêts la veille de l'arrivée : prévenir le manager et le N2.
