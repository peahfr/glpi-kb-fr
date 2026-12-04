---
id: FW-032
titre: "Palo Alto : tunnel IPsec down"
categorie: "Pare-feu > Palo Alto Networks"
niveau: N3
faq: false
mots_cles: [Palo Alto, PAN-OS, IPsec, IKE, show vpn ike-sa, ikemgr, proxy-id]
systemes: [Palo Alto PAN-OS 10.x / 11.x]
references: ["https://docs.paloaltonetworks.com"]
maj: 2026-12
---

## Symptômes

Un tunnel IPsec vers un site distant ou un partenaire reste rouge dans *Network › IPSec Tunnels*.

## Diagnostic

```text
show vpn ike-sa gateway GW-SITE-B
show vpn ipsec-sa tunnel TUN-SITE-B
test vpn ike-sa gateway GW-SITE-B
test vpn ipsec-sa tunnel TUN-SITE-B
less mp-log ikemgr.log
```

*Monitor › Logs › System*, filtre `( subtype eq vpn )` : messages de négociation lisibles.

## Causes probables

- Propositions IKE ou IPsec (profils crypto) différentes.
- Clé prépartagée ou identifiants (peer ID) différents.
- **Proxy-ID** absents ou non symétriques avec un pair qui utilise des sélecteurs (domaines de chiffrement) : fréquent avec un équipement d'un autre constructeur.
- Route vers le réseau distant via l'interface `tunnel.X` absente, ou règle de sécurité entre les zones manquante.

## Résolution

1. Aligner les profils crypto IKE et IPsec avec le partenaire.
2. Définir des proxy-ID identiques (en miroir) à ceux du pair.
3. Ajouter la route statique et les règles de sécurité.
4. Relancer avec les commandes `test vpn`.

## Vérification

Le tunnel est vert et `show vpn flow` montre des compteurs de paquets qui augmentent.

## Escalader si

Le tunnel est instable : vérifier les durées de vie, le monitoring de tunnel et la MTU (NET-008).
