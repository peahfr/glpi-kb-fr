---
id: GLPI-012
titre: "GLPI : authentification unique (SSO) avec Microsoft Entra ID"
categorie: "GLPI > Administration"
niveau: N3
faq: false
mots_cles: [GLPI, SSO, Entra ID, OAuth, OpenID Connect, SAML, authentification unique, Azure AD]
systemes: [GLPI 10 / 11, Microsoft Entra ID]
references: ["https://help.glpi-project.org", "https://learn.microsoft.com/entra/identity-platform/quickstart-register-app"]
maj: 2026-12
---

## Symptômes

On souhaite que les utilisateurs accèdent à GLPI avec leur compte Microsoft 365 (et la double authentification), sans mot de passe supplémentaire.

## Diagnostic

1. Mécanismes possibles : plugin **OAuth SSO** (proposé dans l'offre GLPI Network), ou plugin SAML communautaire ; vérifier la compatibilité avec la version de GLPI.
2. GLPI doit être accessible en HTTPS avec une URL stable.

## Résolution

1. Portail Entra › *Inscriptions d'applications* › *Nouvelle inscription* : nom « GLPI », **URI de redirection** fournie par le plugin (copier-coller exact).
2. Créer un **secret client** (noter sa date d'expiration et l'ajouter à la supervision) ou utiliser un certificat.
3. Dans le plugin : identifiant du locataire, identifiant d'application, secret, et le champ qui fait le lien avec l'utilisateur GLPI (adresse e-mail ou UPN, cohérent avec l'import LDAP de GLPI-011).
4. Restreindre l'accès dans Entra (*Applications d'entreprise* › GLPI › *Affectation requise*) et appliquer l'accès conditionnel avec MFA.
5. Conserver un compte administrateur local GLPI de secours.

## Vérification

Un utilisateur clique sur le bouton de connexion Microsoft, s'authentifie (avec MFA) et arrive dans GLPI avec son profil.

## Escalader si

Connexion impossible après plusieurs mois : le secret client a probablement expiré (MW-013 pour une erreur de redirection similaire).
