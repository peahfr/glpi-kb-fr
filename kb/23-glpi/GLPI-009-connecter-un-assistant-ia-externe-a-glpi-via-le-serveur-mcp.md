---
id: GLPI-009
titre: "Connecter un assistant IA externe à GLPI via le serveur MCP de GLPI AI"
categorie: "GLPI > GLPI AI"
niveau: N3
faq: false
mots_cles: [MCP, Model Context Protocol, GLPI AI, serveur MCP, Claude Desktop, mcp-remote, App-Token, jeton utilisateur, agent IA]
systemes: [GLPI 11/12, plugin GLPI AI 2.x]
references: ["https://help.glpi-project.org/faq/plugins/glpi-ai"]
maj: 2026-12
---

## Symptômes

Vous voulez qu'un assistant IA (client compatible MCP) puisse chercher, lire et, si autorisé, modifier des éléments de GLPI : tickets, articles, équipements.

## Diagnostic

1. Le plugin GLPI AI expose un serveur MCP (point de terminaison *Streamable HTTP* recommandé : `POST /plugins/glpiai/mcp`, et un contrôle d'état `GET /plugins/glpiai/mcp/health`).
2. Le client a besoin de l'URL de GLPI, d'un **App-Token** et d'un **jeton utilisateur** ; l'IA agit avec **les droits de cet utilisateur**.
3. Certains clients de bureau ne savent pas envoyer l'en-tête `App-Token` : passer alors par un relais comme `mcp-remote`.

## Résolution

1. Créer un **compte de service dédié** à l'IA avec un profil limité au strict nécessaire (lecture des tickets et de la base de connaissances, par exemple) — **jamais un super-administrateur**.
2. Créer un client API (filtrage IP) et générer le jeton utilisateur de ce compte.
3. Configurer le client MCP avec l'URL `https://glpi.entreprise.local/plugins/glpiai/mcp` et les en-têtes requis (ou via `mcp-remote`).
4. Le streaming impose de désactiver le buffering côté serveur web (voir GLPI-001).
5. Tracer et revoir régulièrement les actions effectuées par ce compte (historique GLPI).

## Vérification

Le client liste les outils MCP de GLPI et répond à une question du type « quels tickets prioritaires sont ouverts sur le groupe Réseau ? » avec des données réelles.

## Escalader si

Besoin d'écriture (création/modification par l'IA) : valider le périmètre avec le responsable sécurité et commencer en lecture seule.
