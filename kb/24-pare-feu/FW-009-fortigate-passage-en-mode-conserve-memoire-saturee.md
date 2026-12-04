---
id: FW-009
titre: "FortiGate : passage en mode conserve (mémoire saturée)"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, conserve mode, mémoire, memory, proxy, antivirus, sessions, saturation]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Message *conserve mode* dans le tableau de bord ou les journaux ; nouvelles sessions refusées, inspection antivirus contournée ou bloquée, interface d'administration très lente.

## Diagnostic

```text
diagnose hardware sysinfo conserve
get system performance status
diagnose sys top 2 20
```

- `sysinfo conserve` : seuils et état actuel ;
- `performance status` : mémoire, nombre de sessions, CPU ;
- `sys top` : processus les plus consommateurs (rafraîchi toutes les 2 s, 20 lignes ; `q` pour quitter).

## Causes probables

- Petit modèle avec beaucoup de profils en mode **proxy** (antivirus, filtrage web, inspection SSL profonde).
- Nombre de sessions anormal (attaque, boucle, application bavarde).
- Fuite mémoire d'un processus connue dans la version installée.
- Journalisation sur disque ou en mémoire trop volumineuse.

## Résolution

1. Identifier le processus en cause avec `diagnose sys top` et chercher la version dans les notes de publication (bug connu → mise à jour, FW-011).
2. Passer les profils en mode **flux** quand c'est possible.
3. Réduire l'inspection SSL profonde aux catégories utiles.
4. Vérifier le nombre de sessions par source (FW-007) pour repérer une machine anormale.
5. En dernier recours, redémarrer en heures creuses.

## Vérification

`diagnose hardware sysinfo conserve` indique que l'équipement n'est plus en mode conserve, et la mémoire reste stable.

## Escalader si

Le problème revient malgré les ajustements : l'équipement est sous-dimensionné pour l'usage, prévoir un modèle supérieur.
