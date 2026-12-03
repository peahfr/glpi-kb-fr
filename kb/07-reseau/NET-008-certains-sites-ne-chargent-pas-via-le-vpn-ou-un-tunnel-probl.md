---
id: NET-008
titre: "Certains sites ne chargent pas via le VPN ou un tunnel : problème de MTU/MSS"
categorie: "Réseau > Routage et tunnels"
niveau: N3
faq: false
mots_cles: [MTU, MSS, fragmentation, PMTUD, ping -f -l, tcp mss clamping, VPN pages blanches, tunnel]
systemes: [VPN IPsec/SSL, PPPoE, GRE, VXLAN]
references: ["ping -f -l (Windows)", "ping -M do -s (Linux)"]
maj: 2026-12
---

## Symptômes

Via le VPN ou sur un lien PPPoE : le ping et les petites pages fonctionnent, mais certains sites restent blancs, les transferts de fichiers se figent, les connexions TLS restent bloquées après la négociation.

## Diagnostic

Trouver la taille maximale qui passe sans fragmentation :

```
Windows :  ping -f -l 1472 10.20.0.5        (diminuer jusqu'à ce que ça passe)
Linux   :  ping -M do -s 1472 10.20.0.5
```

1472 + 28 octets d'en-têtes = 1500. Si seul `-l 1400` passe, le MTU effectif du chemin est d'environ 1428. Les tunnels consomment des octets (IPsec ~50-70, PPPoE 8, GRE 24, VXLAN 50).

La découverte automatique (PMTUD) échoue quand l'ICMP « Fragmentation needed » est filtré quelque part.

## Résolution

1. **Clamping du MSS TCP** sur l'interface du tunnel (corrige la quasi-totalité des cas TCP) :

```
! Cisco
interface Tunnel0
 ip tcp adjust-mss 1360
```

   Linux : `iptables -t mangle -A FORWARD -p tcp --tcp-flags SYN,RST SYN -j TCPMSS --clamp-mss-to-pmtu` ; FortiGate : `set tcp-mss` sur la politique ou l'interface ; pfSense/OPNsense : option *MSS clamping* de l'interface.
2. Autoriser l'ICMP type 3 code 4 (*fragmentation needed*) sur les pare-feu.
3. Si besoin, réduire le MTU de l'interface tunnel (ex. 1400).

## Vérification

Les sites et transferts problématiques fonctionnent via le tunnel.

## Escalader si

Trafic UDP volumineux concerné (VoIP, VXLAN) : ajuster le MTU de bout en bout avec l'équipe réseau.
