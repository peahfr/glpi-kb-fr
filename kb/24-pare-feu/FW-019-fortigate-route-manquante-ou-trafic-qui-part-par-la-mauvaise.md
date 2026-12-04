---
id: FW-019
titre: "FortiGate : route manquante ou trafic qui part par la mauvaise interface"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, routage, routing table, policy route, route statique, distance, priorité]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Un réseau distant n'est pas joignable, ou le trafic sort par un lien inattendu (Internet au lieu du tunnel, lien secondaire au lieu du principal).

## Diagnostic

```text
get router info routing-table all
get router info routing-table details 10.20.0.10
diagnose firewall proute list
```

- Table de routage active : seules les routes de plus faible **distance** sont installées ; à distance égale, la **priorité** départage.
- `proute list` : les routes par règle (*policy routes*) et les règles SD-WAN sont évaluées **avant** la table de routage.

## Causes probables

- Route statique absente, ou rattachée à une interface tombée (tunnel down : la route disparaît).
- Policy route trop large qui capture le trafic.
- Route plus spécifique apprise dynamiquement (OSPF, BGP) qui l'emporte.

## Résolution

1. Ajouter ou corriger la route statique (réseau, passerelle, interface, distance).
2. Restreindre ou réordonner les policy routes ; ajouter une règle d'exclusion si besoin.
3. Pour les tunnels, prévoir une route *blackhole* de secours (FW-003).
4. Vider les sessions concernées après le changement (FW-007).

## Vérification

`get router info routing-table details <IP>` désigne la bonne interface et le debug flow (FW-001) confirme le chemin.

## Escalader si

Routage dynamique instable (routes qui apparaissent et disparaissent) : voir NET-016 (OSPF) ou NET-017 (BGP).
