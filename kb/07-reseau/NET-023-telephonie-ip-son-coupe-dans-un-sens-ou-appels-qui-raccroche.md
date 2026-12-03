---
id: NET-023
titre: "Téléphonie IP : son coupé dans un sens ou appels qui raccrochent après 30 secondes"
categorie: "Réseau > Téléphonie"
niveau: N3
faq: false
mots_cles: [VoIP, SIP, RTP, audio unidirectionnel, SIP ALG, NAT, 30 secondes, one-way audio, QoS DSCP EF]
systemes: [IPBX (3CX, Asterisk, Teams Phone), pare-feu]
references: ["RFC 3261 (SIP)", "Wireshark : Téléphonie > Appels VoIP"]
maj: 2026-12
---

## Symptômes

L'appel s'établit mais un seul des deux interlocuteurs entend l'autre, ou l'appel se coupe systématiquement au bout de ~30 secondes.

## Diagnostic

1. Capturer un appel (NET-022) et utiliser Wireshark **Téléphonie > Appels VoIP** : les flux RTP circulent-ils dans les deux sens ? Quelles adresses IP sont annoncées dans le SDP ?
2. Une adresse **privée** annoncée vers l'extérieur dans le SDP = problème de NAT.
3. Coupure à 30-32 s : l'ACK SIP n'arrive pas (problème de NAT/ALG sur la signalisation).

## Causes probables

- **SIP ALG** activé sur le pare-feu ou la box : il réécrit mal les paquets SIP.
- Ports RTP non ouverts ou NAT non configuré pour la plage RTP.
- IPBX qui ne connaît pas son adresse publique (paramètre d'adresse externe / réseaux locaux).

## Résolution

1. **Désactiver le SIP ALG** sur le pare-feu et la box opérateur (FortiGate : `config system settings` > `set sip-helper disable` / `set sip-nat-trace disable`, ou retirer la session-helper SIP ; consulter la documentation de chaque équipement).
2. Configurer l'adresse publique et les réseaux locaux dans l'IPBX.
3. Ouvrir/rediriger la plage RTP utilisée par l'IPBX (ex. UDP 10000-20000) vers lui.
4. Mettre en place la QoS : marquage DSCP **EF** pour le RTP, **CS3/AF31** pour la signalisation, VLAN voix dédié.

## Vérification

Audio dans les deux sens et appels de plusieurs minutes sans coupure.

## Escalader si

Trunk SIP opérateur concerné : vérifier avec l'opérateur les adresses autorisées et le mode d'enregistrement.
