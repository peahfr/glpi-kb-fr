---
id: SUP-004
titre: "Zabbix : agent indisponible ou données manquantes"
categorie: "Supervision et observabilité > Zabbix"
niveau: N2
faq: false
mots_cles: [Zabbix, agent indisponible, ZBX rouge, zabbix_agent2, Server, ServerActive, port 10050, 10051, PSK]
systemes: [Zabbix 6.0/7.0 LTS]
references: ["zabbix_get", "/var/log/zabbix/zabbix_agent2.log"]
maj: 2026-12
---

## Symptômes

Icône de disponibilité de l'agent rouge (« ZBX »), éléments en « Non supporté », graphiques vides.

## Diagnostic

1. Mode de l'agent : **passif** (le serveur interroge l'agent sur TCP 10050) ou **actif** (l'agent envoie au serveur sur TCP 10051) ?
2. Depuis le serveur ou le proxy : `zabbix_get -s srv-web01 -k agent.ping` (réponse attendue : 1).
3. Sur l'hôte : `systemctl status zabbix-agent2`, `tail -50 /var/log/zabbix/zabbix_agent2.log`.
4. Le **nom d'hôte** déclaré dans l'agent (`Hostname=`) correspond-il exactement à celui de l'interface Zabbix (pour les vérifications actives) ?

## Causes probables

- `Server=` (passif) ou `ServerActive=` (actif) ne contient pas l'adresse du serveur ou du proxy Zabbix.
- Pare-feu sur 10050/10051.
- Chiffrement PSK/certificat différent entre l'agent et la configuration de l'hôte.
- Hostname différent : les vérifications actives sont refusées (`host [x] not found`).

## Résolution

1. Corriger `/etc/zabbix/zabbix_agent2.conf` (`Server`, `ServerActive`, `Hostname`) puis `systemctl restart zabbix-agent2`.
2. Ouvrir les flux au plus juste.
3. Aligner l'identité et la clé PSK des deux côtés.
4. Élément « Non supporté » : lire la raison (permission, clé inconnue, plugin absent) et l'adapter.

## Vérification

Icône de disponibilité verte et données récentes dans *Dernières données*.

## Escalader si

Serveur Zabbix lui-même surchargé (files d'attente, *pollers* occupés à 100 %) : dimensionnement du serveur/proxy.
