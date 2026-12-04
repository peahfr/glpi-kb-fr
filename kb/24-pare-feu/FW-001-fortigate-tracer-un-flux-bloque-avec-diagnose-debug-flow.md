---
id: FW-001
titre: "FortiGate : tracer un flux bloqué avec diagnose debug flow"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, FortiOS, diagnose debug flow, policy 0, implicit deny, flux bloqué, reverse path check fail]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Une application n'arrive pas à joindre un serveur à travers le FortiGate (*timeout*), alors qu'une règle semble l'autoriser. Les journaux GUI sont vides ou peu clairs.

## Diagnostic

Le *debug flow* montre, paquet par paquet, la décision du pare-feu (route, règle, NAT). En CLI (SSH ou console) :

```text
diagnose debug reset
diagnose debug flow filter clear
diagnose debug flow filter addr 10.0.30.25
diagnose debug flow filter port 1433
diagnose debug flow show function-name enable
diagnose debug console timestamp enable
diagnose debug enable
diagnose debug flow trace start 30
```

Reproduire le flux, puis arrêter : `diagnose debug disable` et `diagnose debug reset`.

## Causes probables

| Message dans la trace | Signification |
|---|---|
| `Denied by forward policy check (policy 0)` | aucune règle ne correspond : règle implicite *deny* |
| `reverse path check fail, drop` | pas de route retour vers la source par l'interface d'entrée (RPF) |
| `find a route: ... via port2` | interface de sortie choisie : vérifier qu'elle est attendue |
| `Allowed by Policy-12: SNAT` | le flux passe : chercher le problème plus loin (serveur, retour) |

## Résolution

1. *Policy 0* : vérifier interfaces source/destination, objets d'adresse, service, ordre des règles (la première qui correspond gagne).
2. *Reverse path* : ajouter la route manquante vers le réseau source.
3. Mauvaise interface de sortie : corriger la route ou la règle SD-WAN (FW-015, FW-019).

## Vérification

La trace affiche `Allowed by Policy-X` et la connexion aboutit (`Test-NetConnection srv -Port 1433`).

## Escalader si

Le flux est autorisé mais le retour n'arrive jamais : capture des deux côtés (FW-002) et vérification du routage asymétrique (NET-015).
