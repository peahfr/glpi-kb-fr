---
id: MW-013
titre: "Keycloak : erreur « Invalid parameter: redirect_uri » à la connexion"
categorie: "Middleware, cache et messagerie > Keycloak et SSO"
niveau: N2
faq: false
mots_cles: [Keycloak, redirect_uri, OIDC, SSO, client, reverse proxy, proxy-headers]
systemes: [Keycloak 25+]
references: ["https://www.keycloak.org/docs/latest/server_admin/", "https://www.keycloak.org/server/reverseproxy"]
maj: 2026-12
---

## Symptômes

En cliquant sur « Se connecter » dans une application, Keycloak affiche « Invalid parameter: redirect_uri ».

## Diagnostic

1. Noter l'URL de redirection envoyée par l'application (paramètre `redirect_uri` dans l'URL de la page d'erreur).
2. Console Keycloak › royaume › *Clients* › client › **Valid redirect URIs** : l'URL doit correspondre exactement (schéma, nom, port, chemin ; le caractère `*` n'est accepté qu'en fin de chemin).

## Causes probables

- L'application envoie `http://` au lieu de `https://` parce qu'elle est derrière un reverse proxy qui ne transmet pas le protocole (WEB-011).
- Nouveau nom de domaine ou port non ajouté au client.
- Mauvais client ou mauvais royaume configuré dans l'application.

## Résolution

1. Ajouter l'URL exacte dans les URI de redirection valides (éviter `*` seul).
2. Configurer l'application (et son proxy) pour générer des URL en https.
3. Si Keycloak est lui-même derrière un proxy, configurer son option de gestion des en-têtes du proxy (`--proxy-headers xforwarded` ou `forwarded` selon le proxy) et son nom d'hôte public (`--hostname`).

## Vérification

La connexion aboutit et l'utilisateur revient dans l'application authentifié.

## Escalader si

Erreur « invalid_client » ou « unauthorized_client » : secret du client expiré ou mauvais type de client, à vérifier dans la configuration.
