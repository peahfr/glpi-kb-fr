---
id: FW-026
titre: "Cisco ASA : failover actif/standby dans un état anormal"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco ASA, failover, haute disponibilité, actif standby, show failover, interface monitoring]
systemes: [Cisco ASA 9.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Le secondaire est en état *Failed* ou *Cold Standby*, ou un basculement inattendu s'est produit.

## Diagnostic

```text
show failover
show failover state
show failover history
```

- État de chaque unité, interfaces surveillées (`Normal`, `Failed`, `No Link`), lien de failover et lien d'état.
- `history` : motif de chaque changement d'état.

## Causes probables

- Interface surveillée sans lien ou sans réponse sur l'une des unités.
- Lien de failover coupé ou instable.
- Versions logicielles différentes entre les deux unités.
- Licences différentes.

## Résolution

1. Réparer l'interface ou le lien en cause (câble, port de commutateur, VLAN).
2. Aligner les versions logicielles (FW-027).
3. Une fois l'incident corrigé, réactiver l'unité si besoin : `failover reset`.
4. Revenir au primaire en heures creuses : `failover active` sur l'unité voulue.

## Vérification

`show failover` indique `This host: Primary - Active` et `Other host: Secondary - Standby Ready`.

## Escalader si

Basculements répétés sans cause matérielle : ouvrir un ticket TAC avec `show failover history` et `show tech-support`.
