---
id: NET-010
titre: "VPN client connecté mais aucune ressource interne accessible"
categorie: "Réseau > VPN"
niveau: N2
faq: false
mots_cles: [VPN connecté pas d'accès, split tunneling, routes VPN, DNS VPN, FortiClient, OpenVPN, WireGuard, conflit réseau maison]
systemes: [FortiClient, OpenVPN, WireGuard, Always On VPN, GlobalProtect]
references: ["route print", "ip route", "Get-DnsClientNrptPolicy"]
maj: 2026-12
---

## Symptômes

Le client VPN indique « Connecté » mais les serveurs, lecteurs réseau ou applications internes sont injoignables.

## Diagnostic

1. Adresse VPN reçue : `ipconfig /all` (interface du VPN).
2. Routes : `route print` (Windows) / `ip route` (Linux) — les réseaux internes passent-ils par l'interface VPN ?
3. Test par IP puis par nom : `Test-NetConnection 10.0.0.25 -Port 445`, puis `Resolve-DnsName srv.entreprise.local`.
4. Réseau local de l'utilisateur : `ipconfig` — sa box utilise-t-elle la **même plage** que l'entreprise (192.168.1.0/24, 10.0.0.0/24) ?

## Causes probables

- **Conflit de plage** entre le réseau domestique et le réseau interne.
- Routes du tunnel séparé (*split tunneling*) incomplètes (nouveau réseau non ajouté).
- DNS interne non poussé par le VPN : fonctionne par IP, pas par nom.
- Politique du pare-feu VPN n'autorisant pas ce réseau/ce groupe d'utilisateurs.

## Résolution

1. Conflit de plage : solution rapide, changer la plage de la box de l'utilisateur ; solution durable, éviter les plages courantes pour les réseaux internes.
2. Ajouter les réseaux manquants dans la configuration du split tunneling (côté passerelle VPN).
3. Pousser les serveurs DNS et le suffixe interne dans la configuration VPN.
4. Vérifier les politiques du pare-feu pour le groupe VPN de l'utilisateur.

## Vérification

Accès par nom aux ressources internes depuis le poste connecté au VPN.

## Escalader si

Problème pour tous les utilisateurs VPN : passerelle VPN, certificat ou licence (N3).
