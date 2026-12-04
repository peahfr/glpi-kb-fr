---
id: GLPI-015
titre: "Assistant IA interne sans abonnement GLPI Network : vLLM, Open WebUI et glpi-kb-fr"
categorie: "GLPI > GLPI AI"
niveau: N3
faq: false
mots_cles: [Open WebUI, vLLM, assistant IA, RAG, base de connaissances, GLPI API, sans GLPI Network, IA locale, souveraineté]
systemes: [Open WebUI, vLLM, GLPI 10 / 11 / 12, Docker]
references: ["https://docs.openwebui.com", "https://docs.openwebui.com/license/", "https://docs.vllm.ai", "https://github.com/peahfr/glpi-kb-fr/tree/main/integrations/openwebui"]
maj: 2026-12
---

## Symptômes

Vous voulez donner aux techniciens un assistant IA qui connaît vos procédures et sait lire un ticket GLPI, **sans abonnement GLPI Network** (prérequis du plugin officiel GLPI AI, GLPI-010) et sans envoyer de données hors de l'entreprise.

## Diagnostic

Architecture proposée, entièrement interne :

| Brique | Rôle |
|---|---|
| **vLLM** (GLPI-010, étapes 1 à 5) | sert le modèle de chat (Ministral 3) et le modèle d'embeddings (BGE-M3) via une API compatible OpenAI |
| **Open WebUI** | interface de chat pour les techniciens, base de connaissances (RAG), gestion des comptes |
| **glpi-kb-fr** | la base de connaissances, importée dans Open WebUI (export Markdown) |
| **Outil GLPI** (`integrations/openwebui/outil_glpi.py` du dépôt) | permet à l'assistant de lire un ticket par l'API REST de GLPI, en lecture seule |

Ce que l'on perd par rapport au plugin officiel : l'assistant n'est pas **dans** l'écran du ticket (c'est un onglet à côté), il n'y a pas d'indexation sémantique des tickets ni de suggestion automatique de catégorie à la création. Ce que l'on gagne : aucun abonnement, et un assistant utilisable aussi hors de GLPI.

Licence : Open WebUI est gratuit, y compris en entreprise, tant que sa marque reste visible (licence BSD-3 avec clause de marque depuis la version 0.6.6, non reconnue comme open source par l'OSI selon l'éditeur). Si une licence OSI est exigée, LibreChat ou AnythingLLM (MIT) remplissent le même rôle.

## Résolution

1. **vLLM** : déployer les deux services et la clé d'API comme dans GLPI-010 (étapes 1 à 5). Autoriser le serveur Open WebUI sur les ports 8000 et 8001 dans le pare-feu du serveur IA.

2. **Open WebUI** (Docker Compose, sur un serveur interne) :

```yaml
services:
  open-webui:
    image: ghcr.io/open-webui/open-webui:main   # épingler une version précise en production
    restart: unless-stopped
    ports:
      - "127.0.0.1:3000:8080"                   # publié derrière un reverse proxy HTTPS (WEB-011)
    environment:
      WEBUI_SECRET_KEY: ${WEBUI_SECRET_KEY}
      ENABLE_SIGNUP: "false"
      ENABLE_OLLAMA_API: "false"
      OPENAI_API_BASE_URL: http://srv-ia.entreprise.local:8000/v1
      OPENAI_API_KEY: ${VLLM_API_KEY}
      RAG_EMBEDDING_ENGINE: openai
      RAG_OPENAI_API_BASE_URL: http://srv-ia.entreprise.local:8001/v1
      RAG_OPENAI_API_KEY: ${VLLM_API_KEY}
      RAG_EMBEDDING_MODEL: bge-m3
    volumes:
      - open-webui:/app/backend/data
volumes:
  open-webui:
```

Les secrets vont dans un fichier `.env` non versionné (`WEBUI_SECRET_KEY`, `VLLM_API_KEY`). Attention : au premier démarrage, Open WebUI enregistre une partie de ces réglages dans sa base ; les modifications ultérieures se font ensuite dans l'interface d'administration (ou avec `ENABLE_PERSISTENT_CONFIG=false`).

3. **Premier compte** : le premier utilisateur créé devient administrateur. Le créer immédiatement, puis brancher l'authentification de l'entreprise (LDAP / Active Directory ou Entra ID, prises en charge par Open WebUI) et réserver l'accès au groupe des techniciens.

4. **Base de connaissances** : télécharger `glpi-kb-fr-markdown.zip` depuis la dernière release (ou une sélection depuis le [sélecteur](https://peahfr.github.io/glpi-kb-fr/)), l'extraire, puis dans Open WebUI : *Espace de travail › Connaissances › Créer*, nommer « glpi-kb-fr », et téléverser le dossier. Les fiches sont découpées et indexées avec BGE-M3.

5. **Outil GLPI** (facultatif, pour lire les tickets) :
   - dans GLPI : *Configuration › Générales › API* : activer l'API REST et la connexion par jeton ; créer un **client API** limité à l'adresse IP du serveur Open WebUI (il fournit l'App-Token) ;
   - créer un compte de service avec un profil **en lecture seule** sur les tickets (et les entités voulues), et générer son jeton d'API ;
   - dans Open WebUI : *Espace de travail › Outils › Créer*, coller le contenu de `integrations/openwebui/outil_glpi.py`, enregistrer, puis renseigner l'URL de GLPI et les deux jetons dans ses réglages (*Valves*). Les outils exécutent du code Python sur le serveur : n'installer que du code relu.

6. **Modèle « Assistant support »** : *Espace de travail › Modèles › Créer* : modèle de base `ministral`, connaissance « glpi-kb-fr » attachée, outil GLPI activé, et une consigne système, par exemple : « Tu assistes les techniciens du support. Réponds en français, appuie-toi d'abord sur la base de connaissances et cite l'identifiant de la fiche utilisée (ex. NET-010). Si un numéro de ticket est donné, lis-le avec l'outil GLPI. Si tu ne sais pas, dis-le. » Partager le modèle avec le groupe des techniciens.

7. **Mises à jour de la base** : à chaque nouvelle release, remplacer les fichiers de la connaissance (ou recréer la collection).

## Vérification

- « Comment débloquer un compte AD verrouillé ? » : la réponse suit la fiche UTIL-001 et la cite.
- « Résume le ticket 4127 et propose une piste » : l'assistant lit le ticket via l'outil (son appel apparaît dans la réponse) et s'appuie sur une fiche.
- Depuis un poste non autorisé, les ports de vLLM ne répondent pas ; le compte GLPI de l'outil ne peut rien modifier.

## Escalader si

Les réponses n'utilisent pas la base : vérifier que la connaissance est bien attachée au modèle et que l'indexation est terminée (paramètres *Documents* de l'administration). Plusieurs dizaines d'utilisateurs simultanés : dimensionner la carte graphique (ou passer au 14B sur une carte plus grande) et superviser vLLM.
