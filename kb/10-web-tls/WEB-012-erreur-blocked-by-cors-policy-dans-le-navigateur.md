---
id: WEB-012
titre: "Erreur « blocked by CORS policy » dans le navigateur"
categorie: "Serveurs web et certificats > Applications web"
niveau: N2
faq: false
mots_cles: [CORS, Access-Control-Allow-Origin, preflight, OPTIONS, API, navigateur, blocked by CORS policy]
systemes: [Navigateurs, Nginx, Apache, API]
references: ["https://developer.mozilla.org/fr/docs/Web/HTTP/CORS"]
maj: 2026-12
---

## Symptômes

Une application web appelle une API sur un autre domaine et la console du navigateur affiche « has been blocked by CORS policy: No 'Access-Control-Allow-Origin' header is present ».

## Diagnostic

1. CORS est une protection **du navigateur** : le même appel avec `curl` fonctionne, ce n'est donc pas un blocage réseau.
2. Onglet *Réseau* des outils de développement : repérer la requête `OPTIONS` (pré-vérification) et sa réponse.
3. L'API doit renvoyer `Access-Control-Allow-Origin` avec l'origine exacte de l'application (schéma + domaine + port).

## Résolution

1. Configurer **côté API** (application ou reverse proxy) les en-têtes, par exemple dans Nginx :

```nginx
add_header Access-Control-Allow-Origin "https://app.entreprise.fr" always;
add_header Access-Control-Allow-Methods "GET, POST, OPTIONS" always;
add_header Access-Control-Allow-Headers "Authorization, Content-Type" always;
if ($request_method = OPTIONS) { return 204; }
```

2. Avec des cookies ou une authentification : ajouter `Access-Control-Allow-Credentials: true` et **ne jamais** utiliser `*` comme origine.
3. Éviter de répondre `*` sur une API qui manipule des données sensibles.

## Vérification

La requête `OPTIONS` renvoie 204 avec les en-têtes, puis la requête réelle aboutit sans erreur dans la console.

## Escalader si

L'API appartient à un tiers : la configuration CORS relève de lui, ou il faut passer par un proxy côté serveur.
