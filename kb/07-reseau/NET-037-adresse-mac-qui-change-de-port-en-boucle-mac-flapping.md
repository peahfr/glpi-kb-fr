---
id: NET-037
titre: "Adresse MAC qui change de port en boucle (MAC flapping)"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [MAC flapping, MACFLAP_NOTIF, boucle, commutateur, teaming, LACP, spanning tree]
systemes: [Cisco IOS, IOS-XE, commutateurs]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Messages du type `%SW_MATM-4-MACFLAP_NOTIF: Host aaaa.bbbb.cccc in vlan 10 is flapping between port Gi1/0/1 and port Gi1/0/2` ; coupures aléatoires pour une machine ou tout un VLAN.

## Diagnostic

1. Identifier l'adresse MAC et les deux ports cités, puis la machine correspondante (NET-024).
2. Regarder ce qui est branché sur ces ports (serveur à deux cartes, commutateur non géré, borne Wi-Fi).
3. Vérifier spanning tree : `show spanning-tree vlan 10` et les changements de topologie (`show spanning-tree detail | include changes`).

## Causes probables

- **Boucle** physique (câble branché entre deux prises, mini-commutateur) : voir NET-004.
- Serveur ou hyperviseur avec deux cartes réseau en *teaming* actif/actif sans agrégation (LACP) côté commutateur.
- Machines virtuelles migrées entre hôtes (flapping ponctuel, normal).
- Adresse MAC dupliquée (clone de VM).

## Résolution

1. Boucle : débrancher le câble ou l'équipement en cause, activer BPDU Guard sur les ports d'accès.
2. Teaming : passer en actif/passif ou configurer un port-channel LACP (NET-020).
3. MAC dupliquée : régénérer l'adresse MAC de la VM clonée (VIRT-012).

## Vérification

Plus aucun message MACFLAP pendant une journée de production.

## Escalader si

Le flapping touche de nombreuses adresses à la fois : boucle étendue, intervention urgente sur le cœur de réseau.
