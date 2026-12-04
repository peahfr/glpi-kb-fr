---
id: GLPI-001
titre: "Brancher GLPI AI sur une IA locale (Ollama) hébergée en interne"
categorie: "GLPI > GLPI AI"
niveau: N2
faq: false
mots_cles: [GLPI AI, Ollama, IA locale, LLM interne, embeddings, bge-m3, Ministral, Mistral, souveraineté, RGPD, plugin glpiai]
systemes: [GLPI 11/12, plugin GLPI AI 2.x, Ollama, Ubuntu 24.04 / Debian 13]
references: ["https://help.glpi-project.org/faq/plugins/glpi-ai", "https://ollama.com"]
maj: 2026-12
---

## Symptômes

Vous voulez utiliser les fonctions IA de GLPI (résumé de ticket, pistes de résolution s'appuyant sur la base de connaissances, classification, recherche de tickets similaires) **sans envoyer les tickets à un fournisseur externe**. Ollama est la voie la plus simple ; pour un serveur de production (requêtes simultanées, clé d'API native), voir GLPI-010 (vLLM).

## Diagnostic

Prérequis à vérifier :
1. GLPI 11 ou 12 et le plugin **GLPI AI** (disponible avec un abonnement GLPI Network).
2. Avec le fournisseur **Ollama**, la documentation du plugin indique que le chat, les actions et les embeddings (recherche par le sens) fonctionnent ; le traitement par lot et la dictée ne sont pas disponibles.
3. Un serveur pour l'IA : une carte graphique de 16 Go de VRAM (ex. RTX 5060 Ti 16 Go, 180 W) fait tourner confortablement un modèle de 12 à 20 milliards de paramètres en laissant de la place au contexte ; les embeddings tournent même sans GPU. Le modèle doit tenir **entièrement** en VRAM, sinon les réponses deviennent très lentes.

## Résolution

1. **Installer Ollama** sur le serveur IA (Linux) et télécharger les modèles :

```bash
curl -fsSL https://ollama.com/install.sh | sh
ollama pull ministral-3:14b    # chat et rédaction : Mistral AI, très bon en français, Apache 2.0 (~9 Go)
ollama pull ministral-3:8b     # petit modèle rapide pour résumés et classification (~6 Go)
ollama pull bge-m3             # embeddings multilingues (recherche par le sens)
# alternatives sur 16 Go : gemma4:12b, gpt-oss:20b
```

2. **Exposer Ollama au seul serveur GLPI** : `systemctl edit ollama` puis `[Service]` / `Environment="OLLAMA_HOST=0.0.0.0:11434"`, redémarrer, et filtrer le port 11434 au pare-feu pour n'autoriser que l'IP de GLPI (Ollama n'a pas d'authentification native : ne jamais l'exposer plus largement ; sinon placer un reverse proxy avec authentification et TLS).
3. **Configurer le plugin** dans GLPI : choisir le fournisseur **Ollama**, indiquer l'URL `http://srv-ia.entreprise.local:11434`, choisir le modèle de chat, le modèle « petit » pour les tâches répétées et le modèle d'**embeddings**. Le modèle d'embeddings est à choisir une fois pour toutes : le changer impose de tout réindexer.
4. Activer les fonctions voulues et les **profils** autorisés (commencer par un groupe pilote de techniciens).
5. **Dimensionner PHP-FPM** : chaque appel au modèle occupe un worker pendant la génération (WEB-008), et désactiver le buffering pour le streaming (nginx : `fastcgi_buffering off;`, `gzip off;` sur les chemins du plugin).
6. Infrastructure sans accès Internet : la tâche automatique `updateModelsDevCatalog` a besoin d'un accès HTTPS sortant ; la désactiver ou autoriser le flux.
7. Le plugin propose aussi un mode « API compatible OpenAI » : un serveur vLLM interne convient si vous préférez cette pile à Ollama (plus de requêtes simultanées).
8. **Alimenter la base de connaissances** (GLPI-002) : sans article pertinent, l'IA ne peut s'appuyer que sur la description du ticket.

## Vérification

Sur un ticket test, « Résumer » et le chat fonctionnent ; la réponse cite un article de la base de connaissances quand il existe. Côté serveur IA, `ollama ps` montre le modèle chargé.

## Escalader si

Temps de réponse trop longs : vérifier que le modèle tient entièrement en VRAM (`ollama ps`, colonne *PROCESSOR* à 100 % GPU), sinon choisir un modèle plus petit (`ministral-3:8b`) ou ajouter de la mémoire graphique. Deux modèles chargés en même temps (chat + petit modèle) doivent tenir ensemble : réglez `OLLAMA_MAX_LOADED_MODELS` ou utilisez le même modèle pour les deux rôles.
