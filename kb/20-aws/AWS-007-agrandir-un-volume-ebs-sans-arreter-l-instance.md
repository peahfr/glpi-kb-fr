---
id: AWS-007
titre: "Agrandir un volume EBS sans arrêter l'instance"
categorie: "Amazon Web Services > EC2"
niveau: N2
faq: false
mots_cles: [EBS, agrandir volume, modify-volume, growpart, xfs_growfs, gp3, optimizing, disque plein EC2]
systemes: [Amazon EBS, Linux, Windows]
references: ["aws ec2 modify-volume"]
maj: 2026-12
---

## Symptômes

Disque plein sur une instance EC2.

## Diagnostic

```bash
aws ec2 describe-volumes --volume-ids vol-0abc… --query "Volumes[].{taille:Size,type:VolumeType,iops:Iops}"
lsblk          # sur l'instance : nvme0n1, partition nvme0n1p1…
```

Une modification de volume n'est possible qu'environ toutes les **6 heures** sur un même volume.

## Résolution

1. **Instantané** du volume par précaution.
2. Agrandir (et en profiter pour passer en **gp3**, souvent moins cher et plus performant que gp2) :

```bash
aws ec2 modify-volume --volume-id vol-0abc… --size 100 --volume-type gp3
aws ec2 describe-volumes-modifications --volume-ids vol-0abc…    # attendre l'état optimizing ou completed
```

3. Étendre dans le système :
   - Linux : `growpart /dev/nvme0n1 1` puis `xfs_growfs -d /` (XFS, Amazon Linux) ou `resize2fs /dev/nvme0n1p1` (ext4) ; LVM : LIN-006 ;
   - Windows : Gestion des disques > **Étendre le volume** (ou `Resize-Partition`).
4. Une réduction est impossible : créer un volume plus petit et copier les données.

## Vérification

`df -h` affiche la nouvelle taille.

## Escalader si

Volumes de bases de données avec exigences de performance : ajuster aussi IOPS et débit gp3.
