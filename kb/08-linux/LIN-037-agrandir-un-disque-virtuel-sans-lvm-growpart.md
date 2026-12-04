---
id: LIN-037
titre: "Agrandir un disque virtuel sans LVM (growpart)"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [growpart, agrandir partition, resize2fs, xfs_growfs, disque virtuel, cloud]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux, VM cloud]
references: ["https://manpages.debian.org/growpart"]
maj: 2026-12
---

## Symptômes

Le disque virtuel a été agrandi dans l'hyperviseur ou le cloud, mais `df -h` affiche toujours l'ancienne taille.

## Diagnostic

```bash
lsblk
df -hT /
```

`lsblk` montre le disque plus grand que la partition. Si la partition contient un volume LVM, suivre plutôt LIN-006.

## Résolution

1. Faire relire la taille du disque si nécessaire : `echo 1 > /sys/class/block/sda/device/rescan`.
2. Installer l'outil (paquet `cloud-guest-utils` sur Debian/Ubuntu, `cloud-utils-growpart` sur RHEL).
3. Agrandir la partition (ici la partition 1 du disque sda ; attention à l'espace : il y a bien un espace entre le disque et le numéro) :

```bash
growpart /dev/sda 1
```

4. Agrandir le système de fichiers :
   - ext4 : `resize2fs /dev/sda1`
   - XFS : `xfs_growfs /` (on indique le point de montage)

## Vérification

`df -h` affiche la nouvelle taille.

## Escalader si

La partition à agrandir n'est pas la dernière du disque (une autre partition la suit) : nécessite une intervention plus lourde (déplacement ou ajout d'un disque).
