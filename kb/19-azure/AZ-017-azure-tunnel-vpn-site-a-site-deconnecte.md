---
id: AZ-017
titre: "Azure : tunnel VPN site à site déconnecté"
categorie: "Microsoft Azure > Réseau Azure"
niveau: N3
faq: false
mots_cles: [Azure VPN Gateway, site à site, IPsec, passerelle de réseau local, IKE, connexion déconnectée]
systemes: [Azure VPN Gateway, FortiGate, Cisco, Palo Alto]
references: ["https://learn.microsoft.com/azure/vpn-gateway/vpn-gateway-troubleshoot-site-to-site-cannot-connect"]
maj: 2026-12
---

## Symptômes

La connexion entre le site et Azure est à l'état *Déconnecté* (*Not connected*) ; les VM Azure ne sont plus joignables depuis le réseau interne.

## Diagnostic

1. Portail Azure › passerelle VPN › *Connexions* : état, données entrantes et sortantes.
2. **Passerelle de réseau local** : adresse IP publique de l'équipement du site et préfixes du réseau local à jour ?
3. Paramètres IPsec/IKE : la passerelle Azure utilise des propositions par défaut ; une **stratégie IPsec personnalisée** peut être définie sur la connexion pour correspondre à l'équipement.
4. Diagnostic : outil *Résoudre les problèmes* (VPN troubleshoot) de la passerelle, ou journaux de diagnostic IKE vers Log Analytics (AZ-016).
5. Côté site : debug IKE de l'équipement (FW-003, FW-024, FW-032).

## Causes probables

- Clé partagée différente.
- Préfixes non symétriques (réseaux annoncés différents des deux côtés).
- Propositions IKE incompatibles, ou passerelle basée sur les stratégies côté site alors qu'Azure attend une passerelle basée sur les routes.
- Changement d'adresse IP publique du site.

## Résolution

1. Aligner la clé, les préfixes et les paramètres IPsec (stratégie personnalisée si besoin).
2. Mettre à jour l'adresse IP de la passerelle de réseau local.
3. En dernier recours, **réinitialiser** la passerelle VPN (coupure de quelques minutes).

## Vérification

La connexion est *Connectée* et les VM Azure répondent depuis le site.

## Escalader si

Coupures régulières : vérifier le DPD et les durées de vie des SA, et envisager une passerelle zone-redondante ou un second tunnel.
