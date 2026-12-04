---
id: FW-038
titre: "Stormshield SNS : un utilisateur nomade ne se connecte pas au VPN SSL"
categorie: "Pare-feu > Stormshield"
niveau: N2
faq: false
mots_cles: [Stormshield, VPN SSL, client VPN SSL, nomade, télétravail, authentification]
systemes: [Stormshield Network Security 4.x / 5.x, Stormshield VPN Client]
references: ["https://documentation.stormshield.eu"]
maj: 2026-12
---

## Symptômes

Le client VPN SSL Stormshield n'aboutit pas, ou se connecte sans donner accès aux ressources internes.

## Diagnostic

1. Journaux du client VPN sur le poste (menu du client).
2. Côté pare-feu : *Monitoring* des utilisateurs connectés et journaux d'authentification.
3. Vérifier que les ports utilisés par le VPN SSL (configurés dans le module VPN SSL, souvent UDP et TCP de repli) sont joignables depuis Internet.

## Causes probables

- Identifiants ou double authentification refusés ; utilisateur absent du groupe autorisé.
- Certificat du pare-feu expiré ou non approuvé par le client.
- Plage d'adresses réservée aux clients VPN épuisée.
- Règle de filtrage manquante entre le réseau des clients VPN et les ressources internes.
- Client trop ancien.

## Résolution

1. Corriger le compte ou le groupe.
2. Renouveler le certificat et redistribuer la configuration au client si nécessaire.
3. Agrandir la plage réservée aux clients.
4. Ajouter les règles de filtrage depuis le réseau VPN vers les ressources, au plus juste.

## Vérification

L'utilisateur apparaît parmi les connectés et joint ses ressources.

## Escalader si

Échec depuis certains réseaux seulement : UDP filtré par le réseau du client, tester le repli TCP.
