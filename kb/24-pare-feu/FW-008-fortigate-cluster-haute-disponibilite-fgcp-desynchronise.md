---
id: FW-008
titre: "FortiGate : cluster haute disponibilité (FGCP) désynchronisé"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, HA, FGCP, cluster, out of sync, checksum, heartbeat, basculement]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Le tableau de bord HA indique *out of sync*, une modification faite sur le primaire n'apparaît pas sur le secondaire, ou un basculement inattendu a eu lieu.

## Diagnostic

```text
get system ha status
diagnose sys ha checksum cluster
```

- `get system ha status` : rôle de chaque membre, priorité, uptime, motif de la dernière élection, état des liens heartbeat.
- `checksum cluster` : comparer les sommes par module ; une différence localise la partie de configuration qui diverge.

## Causes probables

- Lien heartbeat coupé ou instable (câble, commutateur intermédiaire).
- Versions de firmware différentes après une mise à jour interrompue.
- Modification locale faite directement sur le secondaire.
- Licence ou certificat présent sur un seul membre.

## Résolution

1. Vérifier les liens heartbeat (deux liens dédiés recommandés, en direct).
2. Recalculer les sommes : `diagnose sys ha checksum recalculate`.
3. Forcer la synchronisation depuis le primaire : `execute ha synchronize start`.
4. Se connecter au secondaire si besoin : `execute ha manage <index> <compte admin>`.
5. Firmware différent : remettre les deux membres à la même version.

## Vérification

`diagnose sys ha checksum cluster` affiche des sommes identiques et l'état *in sync*.

## Escalader si

Basculements répétés : examiner `diagnose sys ha history read` (selon la version) et les journaux d'événements HA, puis ouvrir un ticket éditeur.
