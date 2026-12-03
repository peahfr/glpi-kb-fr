---
id: VIRT-003
titre: "Proxmox : stockage LVM-thin ou ZFS plein, VM figées"
categorie: "Virtualisation et sauvegarde > Proxmox VE"
niveau: N2
faq: false
mots_cles: [LVM-thin plein, data percent, ZFS plein, VM io-error, thin provisioning, fstrim, discard]
systemes: [Proxmox VE 8/9]
references: ["lvs", "zpool list"]
maj: 2026-12
---

## Symptômes

VM figées avec l'état `io-error`, erreurs d'écriture dans les VM, tâches de sauvegarde ou d'instantané en échec.

## Diagnostic

```bash
lvs -o lv_name,data_percent,metadata_percent pve      # LVM-thin : Data% ou Meta% proche de 100
zpool list ; zfs list -o name,used,avail,refer         # ZFS
pvesm status
```

En allocation dynamique (*thin*), la somme des disques des VM peut dépasser la capacité réelle : le pool se remplit au fil des écritures.

## Résolution

1. Libérer de l'espace : supprimer les instantanés inutiles (`qm listsnapshot`, `qm delsnapshot`), les anciennes VM et modèles.
2. Récupérer l'espace libéré dans les VM : activer l'option **Discard** sur les disques (VirtIO SCSI) puis lancer `fstrim -av` dans les VM Linux (`Optimize-Volume -ReTrim` sous Windows).
3. Métadonnées LVM-thin pleines : `lvextend --poolmetadatasize +1G pve/data` (si le VG a de l'espace libre).
4. Étendre le pool (ajout de disque) ou migrer des VM vers un autre stockage.
5. Reprendre les VM figées après libération : `qm resume <vmid>`.
6. Superviser le taux de remplissage avec une alerte à 80 %.

## Vérification

Data% / capacité ZFS sous 80 % et VM de nouveau en état `running`.

## Escalader si

ZFS au-delà de 90 % : les performances chutent fortement, intervention prioritaire.
