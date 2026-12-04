---
id: VIRT-016
titre: "Snapshots de VM anciens et volumineux : les identifier et les supprimer"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N2
faq: false
mots_cles: [snapshot, instantané, vieux snapshot, delta, performance, datastore plein, RVTools]
systemes: [VMware vSphere, Proxmox VE, Hyper-V]
references: ["https://knowledge.broadcom.com"]
maj: 2026-12
---

## Symptômes

Des VM sont lentes, un datastore se remplit, ou la sauvegarde échoue ; on découvre des snapshots vieux de plusieurs mois.

## Diagnostic

1. Lister les snapshots et leur âge : vSphere (vue *Snapshots* ou PowerCLI `Get-VM | Get-Snapshot | Select-Object VM, Name, Created, SizeGB`), Proxmox (`qm listsnapshot <vmid>`), Hyper-V (`Get-VM | Get-VMSnapshot`).
2. Un snapshot n'est **pas une sauvegarde** : il dépend du disque d'origine et grossit à chaque écriture, ce qui dégrade les performances.

## Résolution

1. Vérifier avec le demandeur que le snapshot n'est plus utile (retour arrière d'une mise à jour validée).
2. Supprimer en heures creuses (la fusion d'un gros snapshot génère beaucoup d'entrées/sorties) ; s'assurer d'avoir assez d'espace libre sur le datastore pendant l'opération.
3. Si vCenter demande une consolidation après la suppression, voir VIRT-004 ; pour Hyper-V, VIRT-006.
4. Règle d'équipe : un snapshot porte le nom du demandeur, la date et le numéro de ticket, et ne dure pas plus de quelques jours ; alarme automatique au-delà.

## Vérification

Plus aucun snapshot de plus de 7 jours, et l'espace du datastore est revenu à un niveau normal.

## Escalader si

La suppression échoue ou reste bloquée à 99 % sur un très gros snapshot : ne pas annuler, surveiller l'espace et contacter le support si nécessaire.
