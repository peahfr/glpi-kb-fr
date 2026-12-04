---
id: FW-007
titre: "FortiGate : une règle modifiée n'a pas d'effet sur les sessions déjà ouvertes"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, session, diagnose sys session, clear session, firewall-session-dirty, règle modifiée]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Après avoir bloqué ou modifié un flux, l'utilisateur ou le serveur continue de communiquer comme avant ; ou après une correction de route, le trafic emprunte toujours l'ancien chemin.

## Diagnostic

Les sessions existantes gardent leurs paramètres. Les lister **avec un filtre** :

```text
diagnose sys session filter clear
diagnose sys session filter src 10.0.30.25
diagnose sys session filter dport 1433
diagnose sys session list
```

## Résolution

1. Toujours définir un filtre **avant** de vider les sessions : sans filtre, `clear` coupe **toutes** les connexions de l'équipement.

```text
diagnose sys session filter src 10.0.30.25
diagnose sys session filter dport 1433
diagnose sys session clear
```

2. Vérifier le comportement global : `config system settings` / `set firewall-session-dirty check-all` (valeur par défaut : les sessions sont réévaluées après une modification de règle).
3. Pour un changement de route, les sessions existantes peuvent rester sur l'ancienne interface : vider les sessions concernées.

## Vérification

`diagnose sys session list` (avec le filtre) ne montre plus que des sessions conformes à la nouvelle règle.

## Escalader si

Le problème touche beaucoup de sessions en production : planifier le vidage en heures creuses et prévenir les utilisateurs.
