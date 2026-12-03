---
id: NET-009
titre: "Tunnel VPN IPsec site à site qui ne monte pas ou tombe"
categorie: "Réseau > VPN"
niveau: N3
faq: false
mots_cles: [IPsec, VPN site à site, phase 1, phase 2, IKEv2, NO_PROPOSAL_CHOSEN, PSK, selectors, DPD]
systemes: [FortiGate, pfSense, OPNsense, Cisco, StrongSwan, Azure VPN Gateway, AWS VPN]
references: ["diagnose vpn ike log (FortiGate)", "swanctl --list-sas (strongSwan)"]
maj: 2026-12
---

## Symptômes

Le tunnel entre deux sites (ou vers le cloud) est *down*, ou monte puis tombe régulièrement ; un seul réseau passe sur plusieurs.

## Diagnostic

Lire les journaux IKE des **deux** côtés au moment de la négociation :
- FortiGate : `diagnose debug application ike -1` puis `diagnose debug enable` ;
- strongSwan : `journalctl -u strongswan` / `swanctl --list-sas` ;
- Cisco : `show crypto ikev2 sa`, `debug crypto ikev2`.

| Message | Cause |
|---|---|
| `NO_PROPOSAL_CHOSEN` (phase 1) | chiffrement/hachage/groupe DH différents |
| `AUTHENTICATION_FAILED` | clé partagée ou identifiants (ID local/distant) différents |
| `TS_UNACCEPTABLE` / phase 2 refusée | sélecteurs de trafic (réseaux locaux/distants) non symétriques |
| Pas de réponse | UDP 500/4500 filtré, IP publique changée, NAT non géré |

## Résolution

1. Aligner strictement les paramètres des deux côtés (version IKE, algorithmes, groupe DH, durées de vie, PFS).
2. Sélecteurs : chaque réseau local d'un côté doit correspondre au réseau distant de l'autre (ou utiliser un tunnel « route-based » 0.0.0.0/0 avec routage).
3. Ouvrir UDP 500 et 4500 (et ESP si pas de NAT-T).
4. Activer DPD (*Dead Peer Detection*) des deux côtés et des durées de vie cohérentes pour éviter les coupures au renouvellement des clés.
5. Vérifier les routes et les politiques de pare-feu autorisant le trafic dans le tunnel.

## Vérification

Phase 1 et phase 2 établies et trafic passant dans les deux sens (`ping` depuis chaque réseau).

## Escalader si

Tunnel vers un partenaire externe : échanger la fiche de paramètres complète avec son équipe réseau.
