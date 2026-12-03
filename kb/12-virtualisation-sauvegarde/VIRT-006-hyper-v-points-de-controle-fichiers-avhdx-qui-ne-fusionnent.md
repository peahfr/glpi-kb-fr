---
id: VIRT-006
titre: "Hyper-V : points de contrôle (fichiers .avhdx) qui ne fusionnent pas"
categorie: "Virtualisation et sauvegarde > Hyper-V"
niveau: N2
faq: false
mots_cles: [Hyper-V, point de contrôle, checkpoint, avhdx, fusion, Saved-Critical, Get-VMSnapshot]
systemes: [Windows Server 2019+ Hyper-V]
references: ["Get-VMSnapshot", "Remove-VMSnapshot"]
maj: 2026-12
---

## Symptômes

Fichiers `.avhdx` qui s'accumulent dans le dossier de la VM, espace disque de l'hôte qui diminue, VM en état « Saved-Critical » quand le volume est plein.

## Diagnostic

```powershell
Get-VMSnapshot -VMName SRV-APP
Get-VM SRV-APP | Get-VMHardDiskDrive | Select Path      # le disque actif est-il un .avhdx ?
Get-VHD "D:\VM\SRV-APP\disque_XXXX.avhdx" | Select ParentPath
```

## Causes probables

- Point de contrôle de sauvegarde (Veeam, Windows Server Backup) non supprimé après un échec.
- Points de contrôle manuels oubliés.

## Résolution

1. Supprimer les points de contrôle visibles et inutiles (la fusion se fait à chaud) :

```powershell
Get-VMSnapshot -VMName SRV-APP | Remove-VMSnapshot
```

2. Suivre la fusion : `Get-VM SRV-APP | Select Name, Status`.
3. Point de contrôle invisible mais `.avhdx` toujours attaché : arrêter la VM, puis fusionner manuellement (**Gestionnaire Hyper-V** > **Modifier le disque** > *Fusionner*, ou `Merge-VHD`) **après sauvegarde des fichiers**, et réattacher le disque parent.
4. Volume plein et VM en Saved-Critical : libérer de l'espace sur le volume avant toute autre action.

## Vérification

La VM utilise de nouveau un `.vhdx` ; plus aucun `.avhdx` dans son dossier.

## Escalader si

Chaîne de disques différenciés cassée (parent introuvable) : restauration depuis sauvegarde.
