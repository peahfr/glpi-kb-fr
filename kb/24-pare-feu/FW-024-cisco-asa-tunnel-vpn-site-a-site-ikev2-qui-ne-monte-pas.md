---
id: FW-024
titre: "Cisco ASA : tunnel VPN site à site IKEv2 qui ne monte pas"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco ASA, IKEv2, IPsec, VPN site à site, crypto map, show crypto ikev2 sa, proposal]
systemes: [Cisco ASA 9.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Le tunnel vers un partenaire ou un site distant reste inactif, ou monte sans faire passer de trafic.

## Diagnostic

```text
show crypto ikev2 sa
show crypto ipsec sa peer 203.0.113.10
show running-config crypto map
debug crypto ikev2 protocol 127
debug crypto ikev2 platform 127
```

Arrêter le debug ensuite : `undebug all`.

## Causes probables

- Propositions IKEv2 ou IPsec différentes (chiffrement, intégrité, groupe DH, PFS).
- Clé prépartagée différente (`tunnel-group ... ipsec-attributes`).
- ACL de chiffrement (*crypto ACL*) non symétrique avec celle du pair.
- Exemption NAT absente (FW-023) : le trafic intéressant n'est jamais chiffré.
- UDP 500/4500 filtré en amont.

## Résolution

1. Aligner les paramètres avec le partenaire, ligne à ligne.
2. Rendre les ACL de chiffrement miroirs exactes.
3. Ajouter l'exemption NAT et la route vers le réseau distant.
4. Générer du trafic intéressant pour déclencher la négociation (`packet-tracer` sur le flux).

## Vérification

`show crypto ipsec sa peer <IP>` affiche des compteurs `#pkts encaps` et `#pkts decaps` qui augmentent.

## Escalader si

Le tunnel tombe à intervalles réguliers : comparer les durées de vie des SA et activer le DPD des deux côtés.
