---
id: UTIL-017
titre: "Demande d'accès à une application métier : circuit de validation"
categorie: "Comptes et accès > Demandes d'accès"
niveau: N1
faq: false
mots_cles: [demande d'accès, application métier, validation manager, habilitation, catalogue de services, GLPI]
systemes: [GLPI, Active Directory, applications métier]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Un utilisateur demande l'accès à une application (ERP, logiciel RH, outil comptable) par téléphone ou par e-mail.

## Diagnostic

Informations à recueillir dans le ticket :
1. Application et **profil** demandé (consultation, saisie, administration).
2. Motif (nouvelle mission, remplacement temporaire, arrivée).
3. Durée (permanente ou jusqu'à une date).
4. Valideur : manager **et** propriétaire de l'application si le profil est sensible.

## Résolution

1. Orienter vers le formulaire du catalogue de services s'il existe (traçabilité, validation automatique).
2. Attendre les validations avant toute action ; ne jamais accorder un droit « en attendant ».
3. Réaliser l'habilitation (groupe AD, UTIL-015, ou administration de l'application), en donnant le **profil minimum** nécessaire.
4. Pour un remplacement temporaire, fixer une date de fin et la noter dans le ticket.

## Vérification

L'utilisateur se connecte avec le bon profil ; les validations sont jointes au ticket.

## Escalader si

Le profil demandé donne des droits élevés (administration, paiements) : validation par le propriétaire de l'application ou le RSSI.
