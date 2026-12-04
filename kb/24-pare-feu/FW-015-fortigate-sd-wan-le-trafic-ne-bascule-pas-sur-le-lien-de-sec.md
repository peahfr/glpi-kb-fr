---
id: FW-015
titre: "FortiGate SD-WAN : le trafic ne bascule pas sur le lien de secours"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, SD-WAN, SLA, health-check, basculement, failover, lien internet, performance SLA]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Le lien Internet principal est coupé ou dégradé, mais le trafic ne passe pas sur le lien secondaire (ou y passe et ne revient jamais).

## Diagnostic

```text
diagnose sys sdwan health-check
diagnose sys sdwan member
diagnose sys sdwan service
```

- État de chaque membre pour chaque *Performance SLA* (alive/dead, latence, gigue, perte).
- Règle SD-WAN appliquée et membre choisi.

## Causes probables

- La sonde du SLA cible une adresse joignable même quand le lien est dégradé (passerelle de l'opérateur), ou une adresse qui ne répond pas aux pings.
- Seuils trop tolérants : le lien est mauvais mais reste « dans le SLA ».
- Route statique SD-WAN absente, ou route plus spécifique hors SD-WAN qui force le lien principal.
- Sessions existantes restées sur l'ancien lien (FW-007).

## Résolution

1. Sondes vers au moins deux cibles fiables sur Internet (résolveurs DNS publics, par exemple), protocole adapté (ping, HTTP, DNS).
2. Seuils réalistes de latence et de perte ; mode de sélection adapté (*lowest cost (SLA)*, *best quality*).
3. Vérifier `get router info routing-table all` : la route par défaut doit pointer vers l'interface `virtual-wan-link` / la zone SD-WAN.
4. Tester en coupant réellement le lien principal pendant une fenêtre de maintenance.

## Vérification

Le membre défaillant passe à *dead*, le trafic bascule en quelques secondes, puis revient au rétablissement.

## Escalader si

Le basculement fonctionne mais les applications coupent : NAT et IP publique différentes sur le lien secondaire (sessions VoIP, VPN), prévoir l'impact applicatif.
