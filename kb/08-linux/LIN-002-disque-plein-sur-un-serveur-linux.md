---
id: LIN-002
titre: "Disque plein sur un serveur Linux"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [disque plein, No space left on device, df -h, du, ncdu, /var/log, partition pleine]
systemes: [Debian, Ubuntu, RHEL]
references: ["man df", "man du"]
maj: 2026-12
---

## Symptômes

`No space left on device`, applications qui plantent, base de données en lecture seule, connexion SSH impossible ou lente.

## Diagnostic

```bash
df -hT                                   # quelle partition est pleine
df -i                                    # inodes épuisés ? (voir LIN-003)
du -xh --max-depth=1 /var | sort -h      # où est l'espace (rester sur la même partition avec -x)
ncdu -x /                                # interactif, si installé
```

Suspects habituels : `/var/log`, `/var/lib/docker`, `/var/cache/apt`, `/tmp`, sauvegardes locales, dumps de base, fichiers `core`.

## Causes probables

- Journaux non rotés ou application trop bavarde.
- Images et conteneurs Docker accumulés (DOCK-002).
- Sauvegardes locales jamais purgées.
- Fichier supprimé mais encore ouvert (LIN-004).

## Résolution

1. Libérer rapidement sans casser :

```bash
journalctl --vacuum-size=500M            # journal systemd
apt-get clean                            # cache des paquets (Debian/Ubuntu)
find /var/log -name "*.gz" -mtime +30 -delete
```

2. Vider un gros journal sans le supprimer (le processus garde son descripteur) : `truncate -s 0 /var/log/appli/app.log`.
3. Corriger la cause : rotation (LIN-018), purge des sauvegardes, nettoyage Docker.
4. Agrandir le volume si l'usage est légitime (LIN-006).

## Vérification

`df -h` montre au moins 15-20 % d'espace libre ; le service concerné redémarre.

## Escalader si

La partition se remplit à nouveau en quelques heures : comportement anormal de l'application à analyser. Mettre en place une alerte de remplissage (SUP-005).
