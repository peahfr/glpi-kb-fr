---
id: FW-037
titre: "Stormshield SNS : tunnel VPN IPsec site à site qui ne monte pas"
categorie: "Pare-feu > Stormshield"
niveau: N3
faq: false
mots_cles: [Stormshield, SNS, IPsec, VPN site à site, IKEv2, correspondant, showSAD]
systemes: [Stormshield Network Security 4.x / 5.x]
references: ["https://documentation.stormshield.eu"]
maj: 2026-12
---

## Symptômes

Le tunnel IPsec vers un site distant apparaît inactif dans le tableau de bord ou la supervision.

## Diagnostic

1. *Monitoring › Tunnels VPN IPsec* : état des politiques et des SA.
2. Journaux VPN IPsec : messages de négociation (proposition refusée, authentification échouée, sélecteurs).
3. En ligne de commande (SSH) : `showSPD` (politiques) et `showSAD` (associations de sécurité établies).

## Causes probables

- Profils de chiffrement IKE / IPsec différents entre les correspondants.
- Clé prépartagée ou certificat invalide (certificat expiré, CRL injoignable).
- Réseaux locaux et distants du tunnel non symétriques avec le pair.
- Règle de filtrage manquante pour le trafic chiffré ou pour IKE (UDP 500/4500).
- Translation (NAT) appliquée au trafic qui devrait passer dans le tunnel.

## Résolution

1. Comparer la configuration avec le correspondant, paramètre par paramètre.
2. Corriger les réseaux du tunnel, puis activer la politique VPN.
3. Ajouter les règles de filtrage pour le trafic entre les deux réseaux, et exclure ce trafic de la translation.

## Vérification

`showSAD` affiche des SA établies et le trafic passe entre les deux sites.

## Escalader si

Tunnel avec un équipement d'un autre constructeur qui reste instable : comparer durées de vie, DPD et options de fragmentation.
