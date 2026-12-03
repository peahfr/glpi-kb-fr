---
id: NET-020
titre: "Agrégation de liens (LACP) qui ne fonctionne pas"
categorie: "Réseau > Commutation"
niveau: N3
faq: false
mots_cles: [LACP, port-channel, agrégation de liens, bonding, etherchannel, suspended, 802.3ad, MLAG]
systemes: [Cisco IOS, Aruba, Linux bonding, Proxmox, VMware, Windows NIC Teaming]
references: ["show etherchannel summary", "cat /proc/net/bonding/bond0"]
maj: 2026-12
---

## Symptômes

Un seul lien sur deux est actif, ports en état *suspended* (s) ou *individual* (I), boucles ou pertes de paquets après création d'une agrégation vers un serveur ou un autre commutateur.

## Diagnostic

```
show etherchannel summary                 ! (P) = dans l'agrégat, (s) suspendu, (I) individuel
show lacp neighbor
```

Linux : `cat /proc/net/bonding/bond0` (mode, état de chaque esclave, *Aggregator ID* identique pour tous).

## Causes probables

- Modes incompatibles : LACP d'un côté, agrégation statique ou *active-backup* de l'autre.
- Paramètres différents sur les ports membres (vitesse, VLAN, mode trunk/access).
- Liens répartis sur deux commutateurs **non empilés** et sans MLAG/vPC.
- Hachage de répartition inadapté (tout le trafic sur un seul lien : normal pour un flux unique).

## Résolution

```
interface range Gi1/0/1 - 2
 channel-group 10 mode active               ! LACP actif
interface Port-channel10
 switchport mode trunk
 switchport trunk allowed vlan 10,20,30
```

Linux (netplan) : `bonds: bond0: interfaces: [eno1, eno2], parameters: {mode: 802.3ad, lacp-rate: fast, transmit-hash-policy: layer3+4}`.

- Configurer les ports membres **à l'identique** (de préférence sur l'interface Port-channel, qui se propage).
- VMware vSwitch standard : pas de LACP, utiliser « Route based on originating virtual port » sans agrégat côté commutateur.

## Vérification

Tous les membres en état (P) / *Aggregator ID* identique, et la coupure d'un lien n'interrompt pas le service.

## Escalader si

Agrégat entre deux commutateurs distincts : nécessite une pile ou du MLAG/vPC.
