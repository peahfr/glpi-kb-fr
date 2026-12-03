---
id: AZ-007
titre: "Agrandir le disque d'une VM Azure"
categorie: "Microsoft Azure > Machines virtuelles"
niveau: N2
faq: false
mots_cles: [disque managé, agrandir disque Azure, az disk update, extension à chaud, growpart, Étendre le volume, disque OS plein]
systemes: [Azure Managed Disks, Linux, Windows]
references: ["az disk update --size-gb"]
maj: 2026-12
---

## Symptômes

Disque OS ou de données plein sur une VM Azure.

## Diagnostic

1. Taille actuelle et type : `az disk show -g rg-app -n vm-web01_OsDisk --query "{taille:diskSizeGb, sku:sku.name}"`.
2. L'agrandissement **à chaud** est possible dans de nombreux cas (sans arrêter la VM) ; sinon, il faut désallouer la VM. Une réduction de taille est impossible.

## Résolution

1. Agrandir le disque Azure (portail : Disques > disque > *Taille + performances*, ou) :

```bash
az disk update -g rg-app -n vm-web01_OsDisk --size-gb 128
```

   (Si l'opération est refusée à chaud : `az vm deallocate` puis réessayer, puis `az vm start`.)
2. Étendre dans le système invité :
   - **Linux** : `growpart /dev/sda 1` (numéro de la partition racine, voir `lsblk`), puis `resize2fs /dev/sda1` ou `xfs_growfs /` ; avec LVM, voir LIN-006. Les images récentes le font souvent automatiquement au redémarrage (cloud-init).
   - **Windows** : Gestion des disques > clic droit sur le volume > **Étendre le volume**, ou `Resize-Partition -DriveLetter C -Size (Get-PartitionSupportedSize -DriveLetter C).SizeMax`.
3. Envisager un niveau de performance supérieur si les IOPS sont aussi un problème (Premium SSD v2, Ultra).

## Vérification

`df -h` ou l'Explorateur affiche la nouvelle capacité.

## Escalader si

Disques avec chiffrement (ADE) ou VM en cluster : vérifier la procédure spécifique avant de modifier.
