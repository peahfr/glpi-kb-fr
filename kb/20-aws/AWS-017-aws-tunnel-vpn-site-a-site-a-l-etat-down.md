---
id: AWS-017
titre: "AWS : tunnel VPN site à site à l'état DOWN"
categorie: "Amazon Web Services > Réseau AWS"
niveau: N3
faq: false
mots_cles: [AWS Site-to-Site VPN, tunnel DOWN, customer gateway, IKE, TunnelState, propagation de routes, BGP]
systemes: [AWS Site-to-Site VPN, FortiGate, Cisco, Palo Alto]
references: ["https://docs.aws.amazon.com/vpn/latest/s2svpn/Troubleshooting.html"]
maj: 2026-12
---

## Symptômes

Les ressources du VPC ne sont plus joignables depuis le site ; la console AWS affiche un ou deux tunnels à l'état *DOWN*.

## Diagnostic

1. Console *VPC › Connexions VPN site à site* › onglet *Détails du tunnel* : état et message de chaque tunnel.
2. Métrique CloudWatch `TunnelState` (1 = UP) et journaux du tunnel (si la journalisation est activée).
3. AWS fournit **deux tunnels** par connexion : l'équipement du site doit idéalement monter les deux.
4. Côté site : debug IKE (FW-003, FW-024, FW-032).

## Causes probables

- Clé prépartagée, version IKE ou propositions différentes.
- L'équipement du site n'initie pas la négociation (AWS ne l'initie pas par défaut, sauf option configurée).
- Tunnel UP mais pas de trafic : **propagation des routes** non activée dans les tables de routage du VPC, groupes de sécurité ou NACL qui bloquent (AWS-022), BGP non établi.

## Résolution

1. Télécharger le fichier de configuration fourni par AWS pour le modèle d'équipement et comparer.
2. Configurer l'équipement pour monter les deux tunnels, avec DPD et trafic régulier.
3. Activer la propagation des routes de la passerelle privée virtuelle dans les tables de routage concernées, ou ajouter les routes statiques.
4. Vérifier groupes de sécurité et NACL.

## Vérification

Les deux tunnels sont *UP* et le trafic passe dans les deux sens.

## Escalader si

Basculements fréquents d'un tunnel à l'autre lors des maintenances AWS : vérifier que le routage du site gère bien les deux tunnels (BGP recommandé).
