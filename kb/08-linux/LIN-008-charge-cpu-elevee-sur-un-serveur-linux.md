---
id: LIN-008
titre: "Charge CPU élevée sur un serveur Linux"
categorie: "Linux > Performances"
niveau: N2
faq: false
mots_cles: [charge CPU, load average, top, htop, processus gourmand, steal, pidstat]
systemes: [Debian, Ubuntu, RHEL]
references: ["man top", "man pidstat"]
maj: 2026-12
---

## Symptômes

Serveur lent, `load average` élevé, alerte de supervision CPU.

## Diagnostic

```bash
uptime                       # load average 1/5/15 min, à comparer au nombre de cœurs (nproc)
top -o %CPU                  # ou htop
pidstat 5 3                  # sysstat : consommation par processus
```

Dans `top`, regarder la ligne `%Cpu(s)` :
- `us`/`sy` élevés → processus qui calculent ;
- `wa` élevé → attente disque (LIN-025), pas un problème CPU ;
- `st` élevé (steal) → la VM manque de CPU sur l'hyperviseur (VIRT-011).

Un load average élevé avec CPU faible indique des processus bloqués en attente d'I/O (état `D`).

## Causes probables

- Pic d'activité normal, tâche planifiée (sauvegarde, indexation).
- Processus en boucle, requêtes lentes en base, attaque (beaucoup de processus PHP-FPM, cryptomineur).

## Résolution

1. Identifier le processus et son origine : `ps -fp <PID>`, `ls -l /proc/<PID>/exe`, `systemctl status <PID>`.
2. Processus légitime en boucle : le redémarrer ; limiter s'il le faut (`renice +10 <PID>`, `CPUQuota=` dans l'unité systemd).
3. Processus inconnu, nom aléatoire, binaire dans `/tmp` : **ne pas le tuer tout de suite**, traiter comme une compromission (SEC-012).
4. Charge structurelle : ajouter des vCPU ou optimiser l'application.

## Vérification

Le load average redescend sous le nombre de cœurs.

## Escalader si

Steal élevé : N2/N3 virtualisation. Requêtes base de données : BDD-003.
