---
id: FW-028
titre: "Cisco FTD : tracer un flux bloqué (firewall-engine-debug et packet-tracer)"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco FTD, Secure Firewall Threat Defense, firewall-engine-debug, packet-tracer, Snort, FMC]
systemes: [Cisco Secure Firewall Threat Defense 7.x, FMC]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un flux est bloqué sur un FTD géré par FMC, sans que les événements de connexion n'expliquent clairement pourquoi.

## Diagnostic

Sur la CLI du FTD (invite `>`) :

```text
packet-tracer input inside tcp 10.0.30.25 50000 10.0.40.10 1433 detailed
system support firewall-engine-debug
system support trace
```

- `packet-tracer` : décision du moteur LINA (routage, NAT, ACL de pré-filtrage).
- `firewall-engine-debug` : décision du moteur Snort (règle de contrôle d'accès appliquée, application, utilisateur, URL). Saisir les filtres demandés (IP, port), reproduire le flux, `Ctrl+C`.
- `system support trace` : combine les deux.
- `system support diagnostic-cli` : accès à la CLI de type ASA (`show conn`, `show asp drop`).

## Résolution

1. Repérer la règle qui bloque (ID affiché par le debug), la corriger dans FMC.
2. Vérifier l'ordre des règles et la règle par défaut de la politique.
3. **Déployer** depuis FMC (une modification non déployée n'a aucun effet).

## Vérification

`firewall-engine-debug` affiche `allow` sur la règle attendue et l'événement de connexion apparaît dans FMC.

## Escalader si

Le debug montre un blocage par une politique d'intrusion ou de fichiers : validation par l'équipe sécurité avant toute exception.
