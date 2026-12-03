---
id: NET-015
titre: "Routage asymétrique : les connexions s'établissent mal ou se coupent"
categorie: "Réseau > Routage et tunnels"
niveau: N3
faq: false
mots_cles: [routage asymétrique, passerelle par défaut, pare-feu stateful, session refusée, rp_filter, deux passerelles]
systemes: [Pare-feu stateful, Linux, Windows Server]
references: ["traceroute dans les deux sens", "sysctl net.ipv4.conf.all.rp_filter"]
maj: 2026-12
---

## Symptômes

Un serveur à deux interfaces ou un réseau avec deux passerelles : certaines connexions échouent, le ping passe mais pas TCP, le pare-feu journalise des paquets refusés « hors session » (*no session matched*, *TCP out of state*).

## Diagnostic

1. `traceroute` de A vers B **et** de B vers A : le chemin retour passe-t-il par le même pare-feu ?
2. Table de routage des deux extrémités (`route print`, `ip route`) : une route plus spécifique ou une seconde passerelle par défaut ?
3. Journaux du pare-feu : SYN vu à l'aller, mais pas le SYN-ACK (parti par un autre chemin).

## Causes probables

- Serveur avec deux cartes réseau (production + administration/sauvegarde) et une seule passerelle par défaut.
- Deux routeurs/pare-feu sur un même réseau, routes statiques incohérentes.
- Liaisons opérateur multiples sans routage symétrique.

## Résolution

1. Une seule passerelle par défaut par serveur ; des **routes statiques** spécifiques pour les autres réseaux via la seconde interface.
2. Linux multi-interfaces : routage par source (`ip rule add from 10.0.50.20 table 100` + `ip route add default via 10.0.50.1 table 100`), et vérifier `rp_filter`.
3. Faire passer les deux sens par le même pare-feu (redessiner les routes), ou en dernier recours autoriser le routage asymétrique sur le pare-feu (affaiblit l'inspection).

## Vérification

Les `traceroute` aller et retour empruntent le même chemin et les sessions s'établissent.

## Escalader si

Architecture multi-sites/multi-liens complexe : revue globale du routage (N3 réseau).
