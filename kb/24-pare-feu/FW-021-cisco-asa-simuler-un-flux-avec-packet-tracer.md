---
id: FW-021
titre: "Cisco ASA : simuler un flux avec packet-tracer"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N2
faq: false
mots_cles: [Cisco ASA, packet-tracer, acl-drop, flux bloqué, NAT, simulation]
systemes: [Cisco ASA 9.x, Cisco Secure Firewall]
references: ["https://www.cisco.com/c/en/us/support/security/adaptive-security-appliance-asa-software/series.html"]
maj: 2026-12
---

## Symptômes

Un flux ne passe pas à travers l'ASA et il faut savoir quelle étape le bloque (route, ACL, NAT, inspection) sans attendre que l'utilisateur reproduise le problème.

## Diagnostic

`packet-tracer` injecte un paquet virtuel et décrit chaque phase de traitement :

```text
packet-tracer input inside tcp 10.0.30.25 50000 10.0.40.10 1433 detailed
```

Paramètres : interface d'entrée (nom `nameif`), protocole, IP et port source, IP et port destination.

## Causes probables

| Ligne du résultat | Interprétation |
|---|---|
| `Drop-reason: (acl-drop) Flow is denied by configured rule` | aucune ACL n'autorise le flux (ou une règle `deny` placée avant) |
| `Phase: ROUTE-LOOKUP` vers une interface inattendue | route manquante ou incorrecte |
| `(no-route) No route to host` | aucune route vers la destination |
| `Phase: NAT` absente ou différente | règle NAT non appliquée (FW-023) |
| `Action: allow` | l'ASA laisse passer : chercher ailleurs (serveur, retour) |

## Résolution

1. Ajouter ou corriger l'entrée d'ACL sur l'interface d'entrée. Depuis ASA 8.3, les ACL utilisent l'**adresse réelle** (non traduite) de la destination.
2. Corriger la route (`show route`).
3. Rejouer `packet-tracer` jusqu'à obtenir `Action: allow`.

## Vérification

`packet-tracer` renvoie `Result: ... Action: allow` et `show conn address 10.0.30.25` affiche la connexion réelle.

## Escalader si

`packet-tracer` autorise mais le flux réel échoue : capture (FW-022) pour voir ce qui arrive vraiment.
