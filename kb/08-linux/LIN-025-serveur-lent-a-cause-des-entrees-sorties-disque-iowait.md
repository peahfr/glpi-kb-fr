---
id: LIN-025
titre: "Serveur lent à cause des entrées/sorties disque (iowait)"
categorie: "Linux > Performances"
niveau: N2
faq: false
mots_cles: [iowait, I/O, iostat, iotop, disque lent, latence disque, await, état D]
systemes: [Debian, Ubuntu, RHEL]
references: ["man iostat", "man iotop"]
maj: 2026-12
---

## Symptômes

Serveur très lent, `wa` élevé dans `top`, load average élevé avec un CPU peu utilisé, processus en état `D`.

## Diagnostic

```bash
iostat -xz 5 3         # paquet sysstat : %util proche de 100 %, r_await/w_await en ms
iotop -oPa             # processus qui lisent/écrivent le plus
ps -eo state,pid,cmd | awk '$1=="D"'
```

Repères : sur SSD, un `await` au-delà de quelques ms est anormal ; sur disque mécanique ou SAN, au-delà de 20-30 ms.

## Causes probables

- Sauvegarde, indexation, `updatedb`, compression de journaux pendant les heures ouvrées.
- Base de données mal indexée qui lit tout le disque.
- Stockage partagé saturé (autres VM du même datastore, VIRT-011), disque en fin de vie.
- Swap intensif (LIN-009).

## Résolution

1. Déplacer les tâches lourdes hors des heures ouvrées ; les rendre moins prioritaires : `ionice -c3 -p <PID>` ou `IOSchedulingClass=idle` dans l'unité systemd.
2. Optimiser l'application (index en base : BDD-003).
3. Migrer vers un stockage plus rapide ou répartir la charge.
4. Vérifier l'état des disques (LIN-030).

## Vérification

`iostat` montre un `%util` et des latences revenus à la normale.

## Escalader si

Latences élevées sur toutes les VM d'un même stockage : N2/N3 virtualisation et stockage.
