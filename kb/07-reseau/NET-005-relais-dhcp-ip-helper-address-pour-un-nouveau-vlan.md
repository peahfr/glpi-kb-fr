---
id: NET-005
titre: "Relais DHCP (ip helper-address) pour un nouveau VLAN"
categorie: "Réseau > Services réseau"
niveau: N2
faq: false
mots_cles: [relais DHCP, ip helper-address, dhcp relay, nouveau VLAN, 169.254, option 82]
systemes: [Cisco IOS, Aruba, HPE, FortiGate, pfSense, OPNsense]
references: ["ip helper-address"]
maj: 2026-12
---

## Symptômes

Les équipements d'un VLAN récemment créé obtiennent une adresse 169.254.x.x alors que l'étendue DHCP existe sur le serveur.

## Diagnostic

Le DHCP fonctionne par diffusion (broadcast) qui ne traverse pas les routeurs. L'interface de passerelle du VLAN doit relayer les requêtes vers le serveur DHCP.

1. Une étendue correspondant au réseau existe-t-elle et est-elle active (ADS-004) ?
2. L'interface VLAN a-t-elle un relais configuré ?
3. Le serveur DHCP voit-il arriver les requêtes ? (journal DHCP, capture NET-022)

## Résolution

Sur l'interface de passerelle du VLAN :

```
! Cisco / Aruba-CX
interface Vlan30
 ip address 10.0.30.1 255.255.255.0
 ip helper-address 10.0.0.15
 ip helper-address 10.0.0.16          ! second serveur DHCP (basculement)
```

- FortiGate : *Interface* > *DHCP Server* > mode **Relay** avec l'IP du serveur.
- pfSense / OPNsense : *Services* > *DHCP Relay*.

Le serveur choisit l'étendue d'après l'adresse de l'interface relais (`giaddr`) : l'étendue doit correspondre exactement au réseau du VLAN. Autoriser UDP 67/68 entre la passerelle et le serveur si un pare-feu est sur le chemin.

## Vérification

`ipconfig /renew` sur un poste du VLAN obtient une adresse de l'étendue.

## Escalader si

Relais en place mais aucune requête n'arrive : vérifier le routage retour et le pare-feu.
