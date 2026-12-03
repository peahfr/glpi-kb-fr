---
id: SEC-006
titre: "Identifiants d'un collaborateur retrouvés dans une fuite de données"
categorie: "Sécurité et réponse à incident > Compromission de compte"
niveau: N2
faq: false
mots_cles: [fuite de données, identifiants exposés, Have I Been Pwned, mot de passe réutilisé, leaked credentials, risque utilisateur]
systemes: [Microsoft Entra ID, Active Directory]
references: ["Entra ID Protection : Leaked credentials", "haveibeenpwned.com (notification de domaine)"]
maj: 2026-12
---

## Symptômes

Alerte « Informations d'identification divulguées » (Entra ID Protection), notification d'un service de surveillance de fuites, ou information d'un partenaire.

## Diagnostic

1. Le mot de passe divulgué est-il le mot de passe **actuel** de l'entreprise ou un mot de passe d'un service tiers (souvent réutilisé) ?
2. Activité suspecte récente sur le compte (SEC-002, journaux de connexion) ?
3. Date de la fuite et date du dernier changement de mot de passe.

## Résolution

1. Forcer le changement de mot de passe et révoquer les sessions par précaution.
2. Expliquer à l'utilisateur, sans jugement : ne pas réutiliser le mot de passe professionnel ailleurs, utiliser un gestionnaire de mots de passe.
3. Vérifier que la MFA est active (et idéalement résistante à l'hameçonnage).
4. En cas d'activité suspecte : traiter comme une compromission (SEC-002).
5. Prévention : liste de mots de passe interdits (Entra Password Protection, y compris pour l'AD local), abonnement à la notification de domaine d'un service de surveillance de fuites.

## Vérification

Mot de passe changé après la date de fuite, aucune connexion suspecte, risque utilisateur corrigé.

## Escalader si

Fuite concernant de nombreux comptes de l'entreprise (fuite d'un prestataire, d'un outil interne) : incident de sécurité à piloter.
