---
id: UTIL-020
titre: "Windows refuse le mot de passe alors que l'utilisateur est sûr de lui"
categorie: "Comptes et accès > Mots de passe"
niveau: N1
faq: true
mots_cles: [mot de passe incorrect, ouverture de session, verr maj, clavier, domaine, nom d'utilisateur incorrect]
systemes: [Windows 10, Windows 11]
references: ["https://support.microsoft.com/windows"]
maj: 2026-12
---

## Symptômes

À l'ouverture de session : « Le nom d'utilisateur ou le mot de passe est incorrect », alors que l'utilisateur est certain de son mot de passe.

## Diagnostic

Vérifier dans l'ordre :
1. **Verr. Maj** activé (voyant du clavier) ?
2. **Langue du clavier** : l'icône en bas à droite de l'écran de connexion indique FR ou EN (un clavier en anglais inverse A/Q et Z/W, et déplace les chiffres).
3. **Pavé numérique** désactivé sur un portable ?
4. Le bon **compte** est-il sélectionné (compte du domaine et non un compte local, ou ancien utilisateur du poste) ?
5. Le mot de passe a-t-il été changé récemment sur un autre appareil ?

## Résolution

1. Désactiver Verr. Maj, sélectionner le clavier français, activer le pavé numérique si besoin.
2. Cliquer sur « Autre utilisateur » et saisir l'identifiant complet (`DOMAINE\identifiant` ou adresse e-mail).
3. Taper le mot de passe dans le champ du nom d'utilisateur pour **voir** ce que le clavier produit, puis l'effacer.
4. Après plusieurs échecs, le compte peut être verrouillé : voir UTIL-001.

## Vérification

La session s'ouvre.

## Escalader si

Mot de passe changé récemment et poste hors réseau (télétravail) : voir UTIL-010.
