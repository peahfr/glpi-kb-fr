---
id: LIN-009
titre: "Mémoire saturée et processus tués par l'OOM killer"
categorie: "Linux > Performances"
niveau: N2
faq: false
mots_cles: [OOM killer, Out of memory, mémoire saturée, free -h, Killed process, swap, fuite mémoire]
systemes: [Debian, Ubuntu, RHEL]
references: ["man free", "dmesg | grep -i oom"]
maj: 2026-12
---

## Symptômes

Un service s'arrête brutalement sans erreur applicative ; `dmesg` affiche `Out of memory: Killed process 1234 (java)`.

## Diagnostic

```bash
free -h                                  # regarder la colonne "available", pas "free"
dmesg -T | grep -iE "oom|killed process"
journalctl -k | grep -i oom
ps aux --sort=-%mem | head
```

Linux utilise la mémoire libre en cache : une colonne `free` faible est normale. Ce qui compte : `available`.

## Causes probables

- Application dimensionnée au-delà de la RAM (JVM `-Xmx`, `innodb_buffer_pool_size`, nombre de workers PHP-FPM).
- Fuite mémoire (consommation qui croît jusqu'au plantage).
- Plusieurs services gourmands sur une petite VM.

## Résolution

1. Dimensionner les applications selon la RAM réelle (laisser 20-25 % pour le système et le cache).
2. Limiter un service avec systemd pour qu'il ne fasse pas tomber le reste : `systemctl edit appli` puis `[Service]` / `MemoryMax=2G`.
3. Ajouter un swap de sécurité si absent (LIN-010).
4. Fuite mémoire : redémarrage planifié en attendant le correctif, et remontée à l'éditeur.
5. Augmenter la RAM si l'usage est légitime.

## Vérification

Plus aucun message OOM pendant plusieurs jours ; `available` reste confortable aux heures de pointe.

## Escalader si

Fuite mémoire avérée dans une application interne : ticket aux développeurs avec la courbe de consommation.
