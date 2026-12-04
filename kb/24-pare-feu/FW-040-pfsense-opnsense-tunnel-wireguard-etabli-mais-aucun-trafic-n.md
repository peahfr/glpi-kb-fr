---
id: FW-040
titre: "pfSense / OPNsense : tunnel WireGuard établi mais aucun trafic ne passe"
categorie: "Pare-feu > pfSense et OPNsense"
niveau: N2
faq: false
mots_cles: [WireGuard, pfSense, OPNsense, handshake, AllowedIPs, VPN, wg show]
systemes: [pfSense 2.7+, OPNsense 24.x+, WireGuard]
references: ["https://docs.opnsense.org", "https://docs.netgate.com"]
maj: 2026-12
---

## Symptômes

Le tunnel WireGuard semble configuré, mais aucun échange ne passe, ou seul le pare-feu est joignable.

## Diagnostic

1. État des pairs : page de statut WireGuard, ou `wg show` en ligne de commande. Un **dernier handshake** récent prouve que les clés et le port fonctionnent.
2. Pas de handshake : port UDP (51820 par défaut) bloqué sur l'interface WAN, clé publique erronée, point de terminaison incorrect.
3. Handshake présent mais pas de trafic : routage ou filtrage.

## Causes probables

- `AllowedIPs` incomplet : le réseau distant n'y figure pas, donc le trafic n'est pas routé dans le tunnel (WireGuard s'en sert aussi comme table de routage).
- Interface WireGuard non assignée, ou aucune règle de pare-feu sur elle.
- Translation sortante (outbound NAT) manquante pour les clients qui doivent sortir sur Internet.
- Chevauchement d'adressage entre les deux sites.

## Résolution

1. Ajouter les réseaux distants dans `AllowedIPs` (des deux côtés).
2. Assigner l'interface, créer les règles de pare-feu sur l'interface WireGuard.
3. Ajouter les routes statiques vers les réseaux distants si elles ne sont pas créées automatiquement.
4. Ajouter la translation sortante si nécessaire.

## Vérification

Un ping vers une machine du réseau distant répond et les compteurs de transfert de `wg show` augmentent.

## Escalader si

Débit faible ou coupures : vérifier la MTU de l'interface WireGuard (souvent 1420, à réduire derrière PPPoE).
