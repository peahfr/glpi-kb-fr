---
id: UTIL-014
titre: "Le nouveau mot de passe est refusé (exigences de complexité ou d'historique)"
categorie: "Comptes et accès > Mots de passe"
niveau: N1
faq: true
mots_cles: [mot de passe refusé, complexité, historique, longueur minimale, changement de mot de passe, Ctrl Alt Suppr]
systemes: [Windows, Active Directory, Microsoft 365]
references: ["https://cyber.gouv.fr/publications/recommandations-relatives-lauthentification-multifacteur-et-aux-mots-de-passe"]
maj: 2026-12
---

## Symptômes

Lors du changement de mot de passe, le message « Le mot de passe fourni ne répond pas aux exigences de longueur, de complexité ou d'historique » apparaît.

## Diagnostic

Le nouveau mot de passe est refusé s'il :
- est trop court (la longueur minimale est fixée par votre entreprise, souvent 12 caractères ou plus) ;
- ne mélange pas assez de types de caractères (majuscules, minuscules, chiffres, caractères spéciaux) ;
- contient votre nom ou identifiant ;
- ressemble à un ancien mot de passe (historique) ;
- a déjà été changé il y a moins d'un jour (durée minimale).

## Résolution

1. Choisir une **phrase de passe** longue et facile à retenir, par exemple quatre mots sans lien entre eux, avec un chiffre et un signe de ponctuation.
2. Ne pas réutiliser un ancien mot de passe en changeant seulement un chiffre.
3. Si vous avez changé votre mot de passe aujourd'hui, attendre le lendemain ou demander au support.

## Vérification

Le changement est accepté ; verrouiller puis déverrouiller la session avec le nouveau mot de passe.

## Escalader si

Aucun mot de passe n'est accepté : contacter le support, qui pourra le réinitialiser (UTIL-003).
