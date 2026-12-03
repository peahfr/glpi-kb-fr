---
id: LIN-006
titre: "Agrandir un volume LVM et son système de fichiers"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [LVM, lvextend, pvresize, growpart, resize2fs, xfs_growfs, agrandir disque, volume logique]
systemes: [Debian, Ubuntu, RHEL, VM]
references: ["man lvextend", "man growpart"]
maj: 2026-12
---

## Symptômes

Une partition basée sur LVM manque de place et le disque virtuel a été agrandi (ou un nouveau disque ajouté).

## Diagnostic

```bash
lsblk -f
pvs; vgs; lvs
```

Repérer : le disque (`/dev/sda`), la partition PV (`/dev/sda3`), le VG et le LV (`/dev/vg0/var`), et le type de FS (ext4 ou xfs).

## Résolution

**Cas 1 – le disque virtuel existant a été agrandi :**

```bash
echo 1 > /sys/class/block/sda/device/rescan   # faire voir la nouvelle taille au noyau
growpart /dev/sda 3                           # paquet cloud-guest-utils / cloud-utils-growpart
pvresize /dev/sda3
```

**Cas 2 – un nouveau disque a été ajouté :**

```bash
pvcreate /dev/sdb
vgextend vg0 /dev/sdb
```

**Puis, dans les deux cas, étendre le LV et le système de fichiers en une commande :**

```bash
lvextend -r -L +20G /dev/vg0/var      # ou -l +100%FREE ; -r redimensionne ext4/xfs automatiquement
```

(Sans `-r` : `resize2fs /dev/vg0/var` pour ext4, `xfs_growfs /var` pour XFS.) Ces opérations se font **à chaud**, sans démonter.

## Vérification

`df -h /var` affiche la nouvelle taille.

## Escalader si

Réduction de volume demandée : XFS ne se réduit pas, ext4 seulement démonté ; opération risquée à planifier avec sauvegarde.
