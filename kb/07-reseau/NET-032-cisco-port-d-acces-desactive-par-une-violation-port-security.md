---
id: NET-032
titre: "Cisco : port d'accès désactivé par une violation port-security"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [Cisco, port-security, psecure-violation, err-disabled, sticky, adresse MAC]
systemes: [Cisco IOS, Cisco IOS-XE]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un utilisateur branche un nouvel équipement (PC remplacé, mini-commutateur, station d'accueil) et le port ne fonctionne plus ; la LED est orange ou éteinte.

## Diagnostic

```text
show interfaces status err-disabled
show port-security interface Gi1/0/5
show port-security address interface Gi1/0/5
show logging | include PSECURE
```

Un message `%PORT_SECURITY-2-PSECURE_VIOLATION` indique l'adresse MAC refusée.

## Causes probables

- Remplacement du poste (nouvelle adresse MAC alors que l'ancienne est mémorisée en *sticky*).
- Station d'accueil ou téléphone IP qui présente une MAC supplémentaire.
- Mini-commutateur branché par l'utilisateur (plusieurs MAC sur le port).

## Résolution

1. Vérifier que le nouvel équipement est légitime.
2. Effacer l'adresse mémorisée : `clear port-security sticky interface Gi1/0/5`.
3. Réactiver le port : `interface Gi1/0/5` → `shutdown` → `no shutdown`.
4. Ajuster le nombre d'adresses autorisées si un téléphone IP est chaîné (`switchport port-security maximum 2`).
5. Envisager la réactivation automatique : `errdisable recovery cause psecure-violation`.

## Vérification

Le port est `connected`, et `show port-security interface` affiche `Secure-up`.

## Escalader si

Violations répétées sur plusieurs ports : possible branchement non autorisé, à signaler à la sécurité.
