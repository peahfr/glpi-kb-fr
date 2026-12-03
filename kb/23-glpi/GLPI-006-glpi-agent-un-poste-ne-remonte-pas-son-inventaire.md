---
id: GLPI-006
titre: "GLPI Agent : un poste ne remonte pas son inventaire"
categorie: "GLPI > Inventaire"
niveau: N2
faq: false
mots_cles: [GLPI Agent, inventaire, poste absent, glpi-agent --force, server url, tag, front/inventory.php, règles d'import]
systemes: [GLPI 10/11/12, GLPI Agent 1.x]
references: ["glpi-agent --help", "Administration > Inventaire"]
maj: 2026-12
---

## Symptômes

Un poste ou un serveur n'apparaît pas dans GLPI, ou sa date de dernier inventaire est ancienne.

## Diagnostic

1. L'agent est-il installé et le service démarré (Windows : service *GLPI Agent* ; Linux : `systemctl status glpi-agent`) ?
2. URL du serveur configurée (Windows : registre `HKLM\SOFTWARE\GLPI-Agent`, Linux : `/etc/glpi-agent/agent.cfg`, paramètre `server`) ?
3. Forcer un inventaire avec journal détaillé :

```bash
glpi-agent --force --debug          # Windows : "C:\Program Files\GLPI-Agent\glpi-agent.bat" --force --debug
```

4. Côté GLPI : *Administration > Inventaire* activé ? Inventaire refusé par une **règle d'import** (*Administration > Règles > Règles d'import et de liaison des équipements*) ? Journal des équipements refusés.

## Résolution

1. Corriger l'URL (`server = https://glpi.entreprise.local/` — l'agent ajoute le point d'entrée d'inventaire), le proxy, ou le certificat (option `ca-cert-file` ou magasin système).
2. Ouvrir le flux HTTPS du poste vers GLPI.
3. Ajuster la règle d'import qui refuse l'équipement.
4. Déployer l'agent par GPO/Intune/Ansible avec la configuration standard (serveur, tag d'entité).

## Vérification

L'équipement apparaît avec une date de dernier inventaire à jour.

## Escalader si

Doublons d'équipements (même machine créée plusieurs fois) : revoir les règles de liaison (numéro de série, UUID).
