---
id: LIN-005
titre: "Système de fichiers passé en lecture seule"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [read-only file system, lecture seule, remount ro, fsck, erreurs disque, dmesg, I/O error]
systemes: [Debian, Ubuntu, RHEL, VM]
references: ["man fsck", "man dmesg"]
maj: 2026-12
---

## Symptômes

`Read-only file system` lors de toute écriture ; services qui s'arrêtent.

## Diagnostic

```bash
dmesg -T | grep -iE "error|ext4|xfs|I/O|remount" | tail -30
mount | grep " ro,"
smartctl -H /dev/sda          # disque physique (voir LIN-030)
```

Le noyau remonte le système de fichiers en lecture seule (`errors=remount-ro`) quand il détecte une incohérence ou des erreurs d'entrée/sortie.

## Causes probables

- Erreurs disque (physique en fin de vie, baie/SAN avec latence ou perte de chemin).
- Stockage de VM saturé (datastore plein, VIRT-005) ou instantané qui a gelé le disque.
- Coupure électrique brutale.

## Résolution

1. Corriger la cause sous-jacente (place sur le datastore, chemin SAN, remplacement du disque).
2. Planifier un arrêt et vérifier le système de fichiers **démonté** (jamais sur un FS monté en écriture) :
   - partition non système : `umount /data && fsck -f /dev/vg0/data` (ext4) ou `xfs_repair /dev/vg0/data` (XFS) ;
   - partition racine : redémarrer et forcer la vérification (`fsck.mode=force` dans la ligne du noyau GRUB) ou démarrer sur un média de secours.
3. Remonter : `mount -o remount,rw /data`.

## Vérification

Écriture test possible (`touch /data/test && rm /data/test`) ; plus d'erreur dans `dmesg`.

## Escalader si

Erreurs I/O répétées ou SMART en échec : remplacement matériel et restauration éventuelle depuis sauvegarde.
