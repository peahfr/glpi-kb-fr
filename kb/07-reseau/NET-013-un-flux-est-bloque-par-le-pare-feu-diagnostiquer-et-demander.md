---
id: NET-013
titre: "Un flux est bloqué par le pare-feu : diagnostiquer et demander l'ouverture"
categorie: "Réseau > Pare-feu"
niveau: N2
faq: false
mots_cles: [pare-feu, flux bloqué, demande d'ouverture de flux, politique, journaux pare-feu, deny, FortiGate, pfSense]
systemes: [FortiGate, pfSense, OPNsense, Palo Alto, Stormshield, Check Point]
references: ["diagnose debug flow (FortiGate)", "Journaux du pare-feu"]
maj: 2026-12
---

## Symptômes

Une application n'arrive pas à joindre un serveur d'une autre zone (autre VLAN, DMZ, autre site, Internet) : *timeout* sur le port.

## Diagnostic

1. Depuis la source : `Test-NetConnection srv -Port 1433` / `nc -vz srv 1433` → *timeout* (filtré) ou *refused* (rien n'écoute) ?
2. Journaux du pare-feu filtrés sur la source et la destination : action **deny** et numéro de règle (souvent la règle implicite par défaut).
3. Outil de traçage du pare-feu :
   - FortiGate : `diagnose debug flow filter addr 10.0.30.25` puis `diagnose debug flow trace start 20` ;
   - pfSense/OPNsense : *Status > System Logs > Firewall* et *Diagnostics > Packet Capture* ;
   - Palo Alto : *Monitor > Traffic* + `test security-policy-match`.

## Résolution

Formaliser une **demande d'ouverture de flux** (à joindre au ticket GLPI) :

| Source (IP/réseau) | Destination (IP/réseau) | Protocole/port | Sens | Justification | Durée |
|---|---|---|---|---|---|
| 10.0.30.25 (srv-app) | 10.0.40.10 (srv-sql) | TCP 1433 | aller (retour géré par l'état) | Application X → base | permanente |

Règles de bonne pratique : le plus précis possible (pas de « any »), objets nommés, commentaire avec le numéro de ticket, revue périodique.

## Vérification

`Test-NetConnection` réussit et le journal montre l'action **accept** sur la nouvelle règle.

## Escalader si

Flux depuis Internet vers l'interne : validation sécurité (publication via reverse proxy/DMZ plutôt qu'ouverture directe).
