---
id: SEC-027
titre: "Wazuh : un agent ne remonte plus d'événements"
categorie: "Sécurité et réponse à incident > SIEM"
niveau: N2
faq: false
mots_cles: [Wazuh, agent, disconnected, ossec.log, 1514, 1515, SIEM, XDR]
systemes: [Wazuh 4.x, Linux, Windows]
references: ["https://documentation.wazuh.com"]
maj: 2026-12
---

## Symptômes

Dans le tableau de bord Wazuh, un agent est *Disconnected* ou *Never connected*, et plus aucune alerte ne provient de ce serveur.

## Diagnostic

1. Sur le serveur Wazuh : `/var/ossec/bin/agent_control -l` (état des agents).
2. Sur l'agent Linux : `systemctl status wazuh-agent` et `tail -n 50 /var/ossec/logs/ossec.log`.
3. Sur l'agent Windows : service *Wazuh*, journal `C:\Program Files (x86)\ossec-agent\ossec.log`.
4. Connectivité : TCP **1514** (communication) et **1515** (enregistrement) vers le serveur.

## Causes probables

- Service arrêté sur l'agent (mise à jour, redémarrage raté).
- Port filtré ou adresse du serveur modifiée.
- Clé d'agent invalide ou agent supprimé côté serveur (réinstallation, clone de VM avec la même clé).
- Version d'agent plus récente que le serveur.

## Résolution

1. Redémarrer le service de l'agent et lire `ossec.log`.
2. Corriger l'adresse du serveur dans `ossec.conf` (`<client><server><address>`) et ouvrir les ports.
3. Clé invalide : supprimer l'agent côté serveur et le réenregistrer.
4. Aligner les versions (le serveur doit être de version égale ou supérieure aux agents).

## Vérification

L'agent est *Active* et de nouveaux événements apparaissent dans le tableau de bord.

## Escalader si

Plusieurs agents se déconnectent en même temps : vérifier la charge et l'espace disque du serveur Wazuh (indexeur).
