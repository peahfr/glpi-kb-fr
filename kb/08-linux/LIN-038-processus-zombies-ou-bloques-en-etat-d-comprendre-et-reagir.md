---
id: LIN-038
titre: "Processus zombies ou bloqués en état D : comprendre et réagir"
categorie: "Linux > Performances"
niveau: N3
faq: false
mots_cles: [zombie, état D, uninterruptible sleep, load average, ps, processus bloqué, NFS]
systemes: [Linux]
references: ["https://man7.org/linux/man-pages/man1/ps.1.html"]
maj: 2026-12
---

## Symptômes

La charge (load average) est très élevée alors que le CPU est peu utilisé ; des processus ne répondent à aucun `kill`, ou des processus `<defunct>` s'accumulent.

## Diagnostic

```bash
uptime
ps -eo pid,ppid,stat,wchan:32,etime,cmd | awk 'NR==1 || $3 ~ /D/'
ps -eo pid,ppid,stat,cmd | awk 'NR==1 || $3 ~ /Z/'
```

- **État D** (sommeil non interruptible) : le processus attend une entrée/sortie (disque lent, montage NFS injoignable, stockage SAN). Il compte dans la charge et ne peut pas être tué tant que l'entrée/sortie n'aboutit pas.
- **État Z** (zombie) : processus terminé dont le parent n'a pas lu le code de sortie. Il ne consomme rien, sauf une entrée dans la table des processus.

## Résolution

1. État D : regarder la colonne `wchan` et les montages (`findmnt -t nfs,nfs4,cifs`) ; rétablir le stockage ou le partage (LIN-023), ou démonter de force (`umount -f -l`) un montage réseau mort.
2. Zombies : identifier le **parent** (colonne `ppid`) ; le redémarrer ou le corriger. Tuer le zombie lui-même ne sert à rien.
3. Vérifier les entrées/sorties disque (LIN-025).

## Vérification

La charge redescend et plus aucun processus ne reste en état D.

## Escalader si

Processus en état D liés au stockage local : vérifier l'état des disques (LIN-030) et du contrôleur ; un redémarrage peut être la seule issue.
