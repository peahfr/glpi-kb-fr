---
id: MSO-011
titre: "Office affiche « Produit sans licence » ou « Échec de l'activation »"
categorie: "Microsoft 365 (utilisateurs) > Office"
niveau: N1
faq: false
mots_cles: [produit sans licence, activation Office, licence Microsoft 365, fonctionnalités réduites, compte Office]
systemes: [Microsoft 365 Apps]
references: ["Centre d'administration Microsoft 365 > Utilisateurs > Licences"]
maj: 2026-12
---

## Symptômes

Bandeau rouge « Produit sans licence », « Fonctionnalités réduites » ou impossibilité de modifier les documents.

## Diagnostic

1. Dans Word : Fichier > **Compte** : quel compte est connecté ? Une adresse personnelle peut être utilisée par erreur.
2. Côté admin : l'utilisateur a-t-il une licence incluant les applications de bureau (Microsoft 365 Business Standard/Premium, E3/E5) ? Une licence « Basic » ou F1 ne donne que les versions web.
3. Nombre d'installations : chaque utilisateur peut activer Office sur un nombre limité d'appareils (https://portal.office.com > Mon compte > Installations).

## Résolution

1. Se déconnecter du compte erroné (Fichier > Compte > **Se déconnecter**) et se reconnecter avec le compte professionnel.
2. Attribuer la bonne licence si elle manque (ou ajouter l'utilisateur au groupe de licences).
3. Libérer une installation sur un ancien appareil depuis le portail.
4. Supprimer les identifiants Office en cache (MSO-002) et redémarrer.

## Vérification

Fichier > Compte affiche « Produit sous licence » avec le compte professionnel.

## Escalader si

Licence correcte mais activation toujours en échec : réparation en ligne d'Office, puis N2 (stratégies d'activation partagée sur RDS).
