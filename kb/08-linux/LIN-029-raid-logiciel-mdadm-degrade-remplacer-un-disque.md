---
id: LIN-029
titre: "RAID logiciel (mdadm) dégradé : remplacer un disque"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [mdadm, RAID dégradé, /proc/mdstat, remplacer disque, RAID1, RAID5, reconstruction]
systemes: [Debian, Ubuntu, RHEL]
references: ["man mdadm"]
maj: 2026-12
---

## Symptômes

E-mail d'alerte mdadm « DegradedArray event », ou `/proc/mdstat` affichant `[U_]` au lieu de `[UU]`.

## Diagnostic

```bash
cat /proc/mdstat
mdadm --detail /dev/md0
smartctl -a /dev/sdb | grep -iE "reallocated|pending|result"
lsblk -o NAME,SIZE,SERIAL,MODEL     # numéro de série pour identifier physiquement le disque
```

## Résolution

1. Retirer proprement le disque défaillant de toutes les grappes où il apparaît :

```bash
mdadm --manage /dev/md0 --fail /dev/sdb1 --remove /dev/sdb1
```

2. Remplacer physiquement le disque (identifier grâce au numéro de série).
3. Recopier la table de partitions depuis le disque sain, puis ajouter le nouveau :

```bash
sfdisk -d /dev/sda | sfdisk /dev/sdb        # MBR/GPT ; pour GPT : sgdisk -R /dev/sdb /dev/sda && sgdisk -G /dev/sdb
mdadm --manage /dev/md0 --add /dev/sdb1
watch cat /proc/mdstat                      # suivre la reconstruction
```

4. Disque de démarrage : réinstaller GRUB sur le nouveau disque (`grub-install /dev/sdb`, ou partition EFI à recopier).
5. Vérifier que les alertes mail de mdadm sont configurées (`MAILADDR` dans `mdadm.conf`).

## Vérification

`/proc/mdstat` affiche `[UU]` à la fin de la reconstruction.

## Escalader si

Deuxième disque en erreur pendant la reconstruction (RAID5) : arrêter toute écriture, sauvegarder ce qui peut l'être, N3.
