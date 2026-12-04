# glpi-kb-fr — Base de connaissances IT en français, prête à importer dans GLPI

**Compatible avec** GLPI · Jira Service Management (Confluence) · ServiceNow · Zendesk · Freshservice · iTop — et tout outil via CSV, Markdown ou JSONL.

**549 fiches de dépannage** pour le support N1, l'administration système et réseau (N2) et l'expertise cloud, DevOps et sécurité (N3), rédigées en français, structurées pour la recherche GLPI **et pour l'IA** (GLPI AI, RAG), importables en une commande.

> Une IA de support ne vaut que ce que vaut sa base de connaissances. Sans fiche pertinente, elle ne peut s'appuyer que sur la description du ticket. Ce dépôt existe pour combler ce vide.

## Contenu

| Domaine | N1 | N2 | N3 | Total |
|---|---:|---:|---:|---:|
| Comptes et accès | 16 | 4 | 0 | 20 |
| Poste de travail Windows | 21 | 9 | 0 | 30 |
| Microsoft 365 (utilisateurs) | 26 | 0 | 0 | 26 |
| Impression et périphériques | 10 | 6 | 0 | 16 |
| Windows Server et Active Directory | 0 | 20 | 7 | 27 |
| Microsoft 365, Entra ID et Intune (administration) | 0 | 17 | 2 | 19 |
| Réseau (dont Cisco IOS / IOS-XE, Aruba) | 1 | 25 | 16 | 42 |
| Pare-feu (Fortinet, Cisco ASA / FTD, Palo Alto, Stormshield, pfSense / OPNsense) | 1 | 23 | 22 | 46 |
| Linux (dont RHEL, Rocky, Alma) | 0 | 40 | 1 | 41 |
| Debian et Ubuntu | 0 | 18 | 0 | 18 |
| Serveurs web et certificats (Nginx, Apache, IIS) | 0 | 16 | 0 | 16 |
| Bases de données (dont SQL Server) | 0 | 10 | 8 | 18 |
| Virtualisation et sauvegarde (VMware, Proxmox, Hyper-V, Veeam) | 1 | 15 | 6 | 22 |
| Conteneurs (Docker / Podman) | 0 | 4 | 10 | 14 |
| Kubernetes (dont OpenShift) | 0 | 3 | 27 | 30 |
| CI/CD (GitHub Actions, GitLab CI, Azure DevOps, Jenkins, Argo CD) | 0 | 5 | 17 | 22 |
| Infrastructure as Code (Terraform, Ansible, AWX, Vault, Packer) | 0 | 3 | 12 | 15 |
| Sécurité et réponse à incident | 3 | 16 | 9 | 28 |
| Supervision (Prometheus, Grafana, Zabbix, Centreon, Loki, Datadog, Dynatrace) | 0 | 16 | 0 | 16 |
| Microsoft Azure | 0 | 17 | 5 | 22 |
| Amazon Web Services | 0 | 17 | 5 | 22 |
| Google Cloud | 0 | 8 | 2 | 10 |
| Middleware (Redis, RabbitMQ, Kafka, Elasticsearch, Tomcat, Keycloak…) | 0 | 3 | 11 | 14 |
| GLPI (dont IA locale : Ollama, vLLM, Open WebUI sans GLPI Network) | 0 | 11 | 4 | 15 |
| **Total** | **79** | **306** | **164** | **549** |

Et une [feuille de route](ROADMAP.md) de près de 90 fiches à venir : la base est faite pour grandir.

## Choisir uniquement ses fiches : le sélecteur web

Toutes les DSI n'ont pas besoin des 549 fiches. Le **sélecteur** permet de cocher uniquement vos technologies (par exemple Fortinet mais pas Palo Alto, VMware mais pas Proxmox), vos niveaux (N1, N2, N3) et les fiches FAQ, de prévisualiser chaque fiche, puis d'exporter pour votre outil.

👉 **[Ouvrir le sélecteur en ligne](https://peahfr.github.io/glpi-kb-fr/)**, ou téléchargez `glpi-kb-fr-selecteur.html` depuis la [dernière release](https://github.com/peahfr/glpi-kb-fr/releases/latest) et ouvrez-le dans votre navigateur, même sans accès Internet.

- Profils de départ : support N1, environnement Microsoft, réseau et sécurité, Linux et DevOps, cloud.
- Exports : CSV GLPI et catégories, CSV générique, JSONL pour un RAG, archive Markdown, et un fichier `selection.json` à passer au script d'import :

```bash
python tools/kb.py push --cible glpi --selection selection.json
```

Tout se passe dans le navigateur : aucune donnée n'est envoyée.

## Démarrage rapide

```bash
git clone https://github.com/peahfr/glpi-kb-fr && cd glpi-kb-fr
pip install -r requirements.txt
export GLPI_URL=https://glpi.entreprise.local GLPI_APP_TOKEN=… GLPI_USER_TOKEN=…
python tools/kb.py push --dry-run     # simulation
python tools/kb.py push               # import (catégories + articles + ciblage)
```

Autre outil ? Même commande avec `--cible confluence | servicenow | zendesk | freshservice | itop` ([guide par outil](IMPORT.md#autres-outils-itsm)).

Pas de Python ? Téléchargez les CSV de la [dernière release](https://github.com/peahfr/glpi-kb-fr/releases/latest) et importez-les avec le plugin **Data Injection**. Tout est détaillé dans [IMPORT.md](IMPORT.md).

## Format d'une fiche

Chaque fiche est un fichier Markdown avec des métadonnées, toujours structurée de la même façon :

```
Symptômes → Diagnostic → Causes probables → Résolution → Vérification → Escalader si
```

- **Messages d'erreur exacts** dans les symptômes et les mots-clés : la recherche GLPI et la recherche sémantique les retrouvent.
- **Commandes prêtes à l'emploi** (PowerShell, Bash, kubectl, az, aws, gcloud…).
- **Niveau** (N1/N2/N3) et **FAQ** : les fiches marquées FAQ sont rédigées pour les utilisateurs finaux.
- **Renvois** entre fiches (ex. « voir UTIL-002 »), vérifiés automatiquement.

## Outils

| Commande | Rôle |
|---|---|
| `python tools/kb.py lint` | vérifie métadonnées, sections, doublons et renvois |
| `python tools/kb.py build` | génère `dist/` : CSV Data Injection, CSV générique, JSONL pour RAG, pages HTML, archives Markdown et HTML, sélecteur web |
| `python tools/kb.py stats` | tableau des fiches par domaine et niveau |
| `python tools/kb.py new LIN "Titre"` | crée une fiche à partir du modèle avec le prochain identifiant |
| `python tools/kb.py push --cible …` | importe / met à jour dans GLPI (défaut), Confluence/JSM, ServiceNow, Zendesk, Freshservice ou iTop |
| `… push --selection selection.json` / `--niveau N1 N2` / `--domaine FW NET` | limite l'import à une sélection du sélecteur web, à des niveaux ou à des domaines |
| `python -m unittest discover -s tests` | tests hors ligne : rendus, exports et connecteurs contre des API simulées |

La CI GitHub Actions vérifie chaque contribution (lint + tests) ; publier une release (ou pousser un tag `vX.Y.Z`) y joint automatiquement tous les exports.

## Utiliser la base avec une IA

- **GLPI AI** : une fois importées, les fiches servent de contexte aux suggestions de résolution et au chat. Pour une IA 100 % locale, voir les fiches [GLPI-001](kb/23-glpi/) (Ollama), GLPI-010 (vLLM) et GLPI-015 (Open WebUI, sans abonnement GLPI Network).
- **Hors GLPI** : `dist/glpi-kb-fr.jsonl` s'indexe directement dans Open WebUI, AnythingLLM, n8n ou tout pipeline RAG.

## Contribuer

Une fiche manque ? Une commande est obsolète ? Voir [CONTRIBUTING.md](CONTRIBUTING.md) — ou ouvrez simplement une issue « Nouvelle fiche » avec le problème et la solution qui a marché pour vous.

## Avertissement

Ces fiches sont fournies sans garantie. Testez toujours une procédure hors production, adaptez-la à votre contexte et respectez vos procédures internes de changement et de sécurité.

## Licence

- Contenu des fiches (`kb/`, `templates/`, documentation) : [CC BY-SA 4.0](LICENSE) — réutilisation libre, y compris commerciale, avec attribution et partage dans les mêmes conditions.
- Code (`tools/`, CI) : [MIT](LICENSE-CODE).

Les fiches sont rédigées en propre ; les documentations officielles citées en références restent la propriété de leurs auteurs.
