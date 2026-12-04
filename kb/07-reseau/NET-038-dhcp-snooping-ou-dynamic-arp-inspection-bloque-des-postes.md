---
id: NET-038
titre: "DHCP snooping ou Dynamic ARP Inspection bloque des postes"
categorie: "Réseau > Commutation"
niveau: N3
faq: false
mots_cles: [DHCP snooping, Dynamic ARP Inspection, DAI, trust, adresse IP fixe, sécurité réseau]
systemes: [Cisco IOS, IOS-XE]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Après activation de protections réseau, certains postes n'obtiennent plus d'adresse IP ou perdent la connectivité ; les équipements en adresse fixe (imprimantes, serveurs) ne communiquent plus.

## Diagnostic

```text
show ip dhcp snooping
show ip dhcp snooping binding
show ip arp inspection statistics
show logging | include DHCP_SNOOPING|DAI
```

Messages typiques : `DHCP_SNOOPING_UNTRUSTED_PORT` (réponse DHCP reçue sur un port non approuvé), `DHCP_SNOOPING_DENY` (ARP refusé par DAI).

## Causes probables

- Port montant vers le serveur DHCP ou le cœur de réseau non déclaré `trust`.
- Relais DHCP (option 82) mal géré.
- Équipement en **adresse fixe** : absent de la table de liaisons DHCP, donc ses ARP sont rejetés par DAI.

## Résolution

1. Déclarer les ports montants et les liens entre commutateurs : `ip dhcp snooping trust` et `ip arp inspection trust`.
2. Équipements à adresse fixe : liaison statique (`ip source binding`) ou ACL ARP dédiée ; mieux, passer ces équipements en réservation DHCP.
3. Ajuster l'option 82 si le serveur DHCP la refuse (`no ip dhcp snooping information option` selon l'architecture).

## Vérification

Les postes obtiennent une adresse, `show ip dhcp snooping binding` les liste, et les compteurs de rejet DAI n'augmentent plus.

## Escalader si

Déploiement à grande échelle : activer d'abord en mode surveillance sur un VLAN pilote.
