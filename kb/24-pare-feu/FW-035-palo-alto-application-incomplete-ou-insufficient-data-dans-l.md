---
id: FW-035
titre: "Palo Alto : application « incomplete » ou « insufficient-data » dans les journaux"
categorie: "Pare-feu > Palo Alto Networks"
niveau: N3
faq: false
mots_cles: [Palo Alto, App-ID, incomplete, insufficient-data, routage asymétrique, handshake]
systemes: [Palo Alto PAN-OS 10.x / 11.x]
references: ["https://docs.paloaltonetworks.com"]
maj: 2026-12
---

## Symptômes

Les journaux de trafic affichent l'application `incomplete` ou `insufficient-data` et l'application réelle ne fonctionne pas.

## Diagnostic

- `incomplete` : la poignée de main TCP n'a pas abouti (pas de SYN-ACK vu par le pare-feu).
- `insufficient-data` : la session s'est établie mais trop peu de données ont circulé pour identifier l'application.

Vérifier la session : `show session all filter source 10.0.30.25 destination 10.0.40.10` et le motif de fin de session dans le journal.

## Causes probables

- `incomplete` : serveur arrêté ou filtré, route retour qui ne passe pas par le pare-feu (routage asymétrique, NET-015), port fermé.
- `insufficient-data` : scans, tests de supervision qui ouvrent et ferment la connexion, applications qui attendent une donnée du serveur.

## Résolution

1. `incomplete` : vérifier que le serveur écoute, que son pare-feu local accepte le flux, et que la réponse revient par le Palo Alto (passerelle, routes).
2. `insufficient-data` lié à la supervision : souvent normal, ne rien ouvrir de plus.
3. Si l'application réelle échoue : capturer (*Monitor › Packet Capture*) sur les étapes *receive* et *transmit* pour voir où le flux s'arrête.

## Vérification

Le journal identifie l'application attendue (par exemple `mssql-db`) avec l'action `allow`.

## Escalader si

Routage asymétrique imposé par l'architecture : à traiter avec l'équipe réseau (conception), pas par une exception sur le pare-feu.
