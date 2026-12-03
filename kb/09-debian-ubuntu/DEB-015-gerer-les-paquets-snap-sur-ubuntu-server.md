---
id: DEB-015
titre: "Gérer les paquets snap sur Ubuntu Server"
categorie: "Debian et Ubuntu > Paquets"
niveau: N2
faq: false
mots_cles: [snap, snapd, snap refresh, désinstaller snap, loop devices, lxd snap]
systemes: [Ubuntu 22.04/24.04]
references: ["man snap"]
maj: 2026-12
---

## Symptômes

Nombreux périphériques `/dev/loopX` dans `df`, mises à jour automatiques de snaps qui redémarrent un service (ex. LXD, microk8s) en pleine journée, ou espace disque consommé par d'anciennes révisions.

## Diagnostic

```bash
snap list --all                     # révisions installées (disabled = anciennes)
snap refresh --time                 # planification des mises à jour
df -h | grep loop
```

## Résolution

1. Planifier les mises à jour dans une fenêtre de maintenance :

```bash
snap set system refresh.timer=sat,03:00-05:00
snap refresh --hold=72h <snap>       # reporter ponctuellement
```

2. Limiter le nombre de révisions conservées : `snap set system refresh.retain=2`.
3. Supprimer les anciennes révisions : `snap list --all | awk '/disabled/{print $1, $3}' | while read n r; do snap remove "$n" --revision="$r"; done`.
4. Si snap est inutile sur le serveur : supprimer les snaps puis `apt purge snapd` (vérifier qu'aucun service n'en dépend, ex. LXD).
5. Masquer les périphériques loop des supervisions disque (filtre sur le type `squashfs`).

## Vérification

`snap list --all` ne montre plus que les révisions utiles et les mises à jour se font dans la fenêtre prévue.

## Escalader si

Service de production livré en snap (microk8s, LXD) : coordonner les rafraîchissements avec l'équipe applicative.
