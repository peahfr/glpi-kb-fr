---
id: LIN-004
titre: "Espace disque non libéré après suppression d'un fichier"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [fichier supprimé, deleted, lsof +L1, espace non libéré, descripteur ouvert, df du différent]
systemes: [Debian, Ubuntu, RHEL]
references: ["man lsof"]
maj: 2026-12
---

## Symptômes

Un gros fichier (journal) a été supprimé avec `rm` mais `df` montre toujours la partition pleine ; `du` et `df` donnent des résultats très différents.

## Diagnostic

Le fichier est toujours ouvert par un processus : l'espace n'est rendu qu'à la fermeture du descripteur.

```bash
lsof +L1 | sort -k7 -n | tail       # fichiers supprimés encore ouverts (colonne SIZE)
# Sans lsof :
find /proc/*/fd -ls 2>/dev/null | grep '(deleted)'
```

## Résolution

1. Redémarrer proprement le service qui détient le fichier (`systemctl restart <service>`) ou lui demander de rouvrir ses journaux (`systemctl reload`, signal `HUP` selon l'application).
2. Si le redémarrage est impossible immédiatement, tronquer le fichier via le descripteur :

```bash
: > /proc/<PID>/fd/<FD>
```

3. À l'avenir, vider un journal actif avec `truncate -s 0 fichier` plutôt que `rm`, et configurer logrotate avec `copytruncate` ou `postrotate` (LIN-018).

## Vérification

`df -h` affiche l'espace libéré ; `lsof +L1` ne liste plus le fichier.

## Escalader si

Le processus est un composant critique non redémarrable en journée : planifier l'intervention.
