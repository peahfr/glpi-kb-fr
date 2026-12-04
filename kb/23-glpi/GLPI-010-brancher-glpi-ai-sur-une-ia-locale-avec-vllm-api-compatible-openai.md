---
id: GLPI-010
titre: "Brancher GLPI AI sur une IA locale avec vLLM (API compatible OpenAI)"
categorie: "GLPI > GLPI AI"
niveau: N3
faq: false
mots_cles: [GLPI AI, vLLM, IA locale, API compatible OpenAI, Ministral, Mistral, bge-m3, embeddings, souveraineté, RGPD, UFW, Docker]
systemes: [GLPI 11/12, plugin GLPI AI 2.x, vLLM, Ubuntu 24.04 / Debian 13, NVIDIA 16 Go]
references: ["https://help.glpi-project.org/doc-plugins/fr/plugins-glpi-network/glpi-ai", "https://docs.vllm.ai", "https://recipes.vllm.ai/mistralai/Ministral-3-14B-Instruct-2512", "https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512"]
maj: 2026-12
---

## Symptômes

Vous voulez les fonctions IA de GLPI (résumé de ticket, pistes de résolution appuyées sur la base de connaissances, suggestion de catégorie et d'urgence, tickets similaires) **sans qu'aucun ticket ne sorte du réseau interne**, avec un serveur d'inférence de production : **vLLM** plutôt qu'Ollama (plusieurs requêtes simultanées, clé d'API native, API compatible OpenAI). Pour Ollama, voir GLPI-001.

## Diagnostic

1. **GLPI** 11 ou 12, plugin **GLPI AI** 2.x (abonnement GLPI Network). L'assistant du plugin propose un fournisseur **auto-hébergé compatible OpenAI** (clé d'API, URL de l'hôte, modèle, ID de modèle personnalisé). La documentation prévient que des incompatibilités partielles sont possibles selon l'infrastructure : **validez sur une instance de recette**.
2. **Serveur IA** Linux avec une carte NVIDIA de **16 Go** (ex. RTX 5060 Ti 16 Go) et le pilote propriétaire récent (`nvidia-smi` doit répondre). vLLM sert **un modèle par processus** : on lance deux services sur la même carte, chacun avec sa part de mémoire.
3. **Modèles** (Apache 2.0) :
   - chat et rédaction : `mistralai/Ministral-3-8B-Instruct-2512` (Mistral AI, poids FP8 officiels, ~9 Go) ;
   - recherche par le sens : `BAAI/bge-m3` (embeddings multilingues, ~2 Go).
   - Le 14B officiel (FP8) demande environ 24 Go : il ne tient pas sur 16 Go. Sur une carte Blackwell, une version quantifiée NVFP4 (`RedHatAI/Ministral-3-14B-Instruct-2512-NVFP4`) est à tester en recette.

## Causes probables

Échecs les plus fréquents : mémoire GPU insuffisante au démarrage du second service (somme des `--gpu-memory-utilization` > 0,9), dépôt Hugging Face dont les conditions n'ont pas été acceptées, port exposé à tout le réseau, URL ou nom de modèle mal saisi dans le plugin.

## Résolution

1. **Installer vLLM** dans un environnement dédié :

```bash
sudo useradd -r -m -d /srv/vllm vllm
sudo -u vllm bash -c 'cd /srv/vllm && curl -LsSf https://astral.sh/uv/install.sh | sh'
sudo -u vllm bash -c 'cd /srv/vllm && ~/.local/bin/uv venv venv && source venv/bin/activate && ~/.local/bin/uv pip install -U vllm --torch-backend auto'
```

2. **Secrets** dans `/etc/vllm/vllm.env` (droits `600`, propriétaire `vllm`) :

```ini
VLLM_API_KEY=une-cle-longue-et-aleatoire     # openssl rand -hex 32
HF_HOME=/srv/vllm/hf
HF_TOKEN=hf_xxx                               # si le dépôt demande d'accepter ses conditions
# HF_HUB_OFFLINE=1                            # à activer après le premier téléchargement
```

3. **Service de chat** `/etc/systemd/system/vllm-chat.service` :

```ini
[Unit]
Description=vLLM - Ministral 3 8B (chat)
After=network-online.target

[Service]
User=vllm
EnvironmentFile=/etc/vllm/vllm.env
ExecStart=/srv/vllm/venv/bin/vllm serve mistralai/Ministral-3-8B-Instruct-2512 \
  --served-model-name ministral --host 0.0.0.0 --port 8000 \
  --tokenizer_mode mistral --config_format mistral --load_format mistral \
  --max-model-len 16384 --gpu-memory-utilization 0.75
Restart=on-failure

[Install]
WantedBy=multi-user.target
```

4. **Service d'embeddings** `/etc/systemd/system/vllm-embed.service` : même modèle de fichier avec `After=vllm-chat.service`, et :

```ini
ExecStart=/srv/vllm/venv/bin/vllm serve BAAI/bge-m3 \
  --served-model-name bge-m3 --host 0.0.0.0 --port 8001 \
  --gpu-memory-utilization 0.15
```

```bash
sudo systemctl daemon-reload && sudo systemctl enable --now vllm-chat vllm-embed
journalctl -u vllm-chat -f        # attendre « Application startup complete »
```

Une fois les modèles téléchargés, décommentez `HF_HUB_OFFLINE=1` et redémarrez : le serveur ne contacte plus Internet.

5. **Restreindre l'accès** au seul serveur GLPI (vLLM vérifie la clé, le pare-feu limite qui peut essayer) :

```bash
sudo ufw allow from 10.0.0.10 to any port 8000:8001 proto tcp   # IP du serveur GLPI
sudo ufw enable
```

**Attention avec Docker** : si vous lancez vLLM en conteneur (`vllm/vllm-openai`), les ports publiés avec `-p` **contournent les règles UFW**. Publiez-les sur l'adresse interne uniquement (`-p 10.0.0.20:8000:8000`) et filtrez dans la chaîne `DOCKER-USER`, ou utilisez l'installation systemd ci-dessus.

6. **Configurer le plugin** dans GLPI (assistant GLPI AI) :
   - fournisseur 1 « vLLM chat » : type auto-hébergé compatible OpenAI, URL `http://srv-ia.entreprise.local:8000` (selon la version, avec ou sans `/v1` : utilisez « Tester la connexion »), clé = `VLLM_API_KEY`, modèle personnalisé `ministral`, à définir par défaut ;
   - fournisseur 2 « vLLM embeddings » : même type, port `8001`, modèle `bge-m3`, puis **Embeddings › Moteur** = ce fournisseur. Le modèle d'embeddings se choisit une fois pour toutes : en changer impose de réindexer. Si votre version ne propose pas les embeddings pour ce type de fournisseur, la recherche de tickets similaires fonctionne par mots-clés ;
   - fonctionnalités : Résumer, Assistant de rédaction, Suggérer la catégorie, Suggérer l'urgence ; habilitations : commencer par « Seulement moi » ou un groupe pilote ;
   - désactiver la tâche `updateModelsDevCatalog` si le serveur GLPI n'a pas d'accès HTTPS sortant.
7. **Côté serveur GLPI** (recommandations de la documentation du plugin) : `pm.max_children` relevé (ex. 40 selon la RAM), et pour nginx sur `/plugins/glpiai/` : `fastcgi_read_timeout 300s; fastcgi_buffering off; gzip off;`.
8. **Importer la base de connaissances** (GLPI-002) puis lancer l'indexation sémantique depuis le plugin.

## Vérification

Depuis le serveur GLPI :

```bash
curl -s http://srv-ia.entreprise.local:8000/v1/models -H "Authorization: Bearer $VLLM_API_KEY"   # → "ministral"
curl -s http://srv-ia.entreprise.local:8001/v1/models -H "Authorization: Bearer $VLLM_API_KEY"   # → "bge-m3"
curl -s -o /dev/null -w '%{http_code}\n' http://srv-ia.entreprise.local:8000/v1/models          # sans clé → 401
```

Depuis un autre poste, les ports 8000 et 8001 ne répondent pas. Sur un ticket test, « Résumer » fonctionne et la suggestion cite un article de la base. Sur le serveur IA, `nvidia-smi` montre les deux processus vLLM (environ 12 Go et 2,4 Go réservés).

## Escalader si

Le second service refuse de démarrer faute de mémoire : baisser `--max-model-len` (8192) ou `--gpu-memory-utilization` du chat (0,70). Réponses tronquées ou erreurs de format dans GLPI : vérifier les journaux (`journalctl -u vllm-chat`) et la version du plugin, la compatibilité OpenAI pouvant être partielle.
