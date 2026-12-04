---
id: IMP-013
titre: "Impression sécurisée par badge : le document n'apparaît pas sur le copieur"
categorie: "Impression et périphériques > Imprimantes"
niveau: N1
faq: true
mots_cles: [impression sécurisée, badge, follow-me, PaperCut, Uniflow, libération, copieur]
systemes: [PaperCut, Canon Uniflow, Ricoh, Xerox, Kyocera]
references: ["https://www.papercut.com/support/"]
maj: 2026-12
---

## Symptômes

L'utilisateur badge sur le copieur mais son document n'est pas dans la liste, ou le badge n'est pas reconnu.

## Diagnostic

1. Le document a-t-il été envoyé sur la **file d'impression sécurisée** (et non directement sur une imprimante) ?
2. Combien de temps s'est-il écoulé ? Les travaux non libérés sont supprimés après un délai (souvent quelques heures).
3. Le badge est-il associé au compte (nouveau badge, badge remplacé) ?
4. L'utilisateur est-il connecté avec son propre compte sur le PC (et non un compte partagé) ?

## Résolution

1. Renvoyer l'impression en choisissant la file sécurisée.
2. Badge non reconnu : l'associer au compte (souvent en saisissant identifiant et mot de passe sur le copieur lors du premier passage).
3. Vérifier dans la console de la solution (PaperCut, Uniflow) que le travail est bien arrivé pour cet utilisateur.

## Vérification

Le document apparaît dans la liste après le badgeage et s'imprime.

## Escalader si

Aucun travail n'arrive pour personne : serveur d'impression sécurisée ou licence en panne (N2).
