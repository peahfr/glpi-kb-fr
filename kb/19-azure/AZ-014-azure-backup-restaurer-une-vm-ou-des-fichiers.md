---
id: AZ-014
titre: "Azure Backup : restaurer une VM ou des fichiers"
categorie: "Microsoft Azure > Sauvegarde"
niveau: N2
faq: false
mots_cles: [Azure Backup, coffre Recovery Services, restaurer VM Azure, récupération de fichiers, point de restauration, suppression réversible]
systemes: [Azure Backup, Recovery Services vault]
references: ["Coffre Recovery Services > Éléments de sauvegarde"]
maj: 2026-12
---

## Symptômes

Besoin de récupérer une VM Azure endommagée, supprimée, ou seulement quelques fichiers.

## Diagnostic

1. Coffre **Recovery Services** (ou coffre de sauvegarde) > **Éléments de sauvegarde** > Machine virtuelle Azure : la VM est-elle protégée ? Date du dernier point de restauration réussi ?
2. Élément supprimé : la **suppression réversible** conserve les sauvegardes 14 jours (par défaut) ; il est possible d'annuler la suppression.

## Résolution

**Fichiers seulement** : élément de sauvegarde > **Récupération de fichiers** > choisir le point > télécharger et exécuter le script : les disques de la sauvegarde sont montés sur une machine (VM Azure de préférence), copier les fichiers, puis **démonter** depuis le portail.

**VM complète** : **Restaurer la VM** > point de restauration > options :
- **Créer une machine virtuelle** (nouvelle VM, nom différent : idéal pour un test sans toucher à la production) ;
- **Restaurer les disques** (puis créer/attacher manuellement, pour garder une configuration particulière) ;
- **Remplacer l'existant** (remplace les disques de la VM actuelle).

Après restauration : vérifier IP, DNS, appartenance au domaine (UTIL-004 si la relation d'approbation est rompue), extensions et sauvegarde de la nouvelle VM.

Tester ces restaurations régulièrement (VIRT-008) et activer l'**immuabilité** et la suppression réversible améliorée sur le coffre (VIRT-010).

## Vérification

Fichiers récupérés ou VM démarrée et fonctionnelle.

## Escalader si

Aucun point de restauration exploitable : vérifier les sauvegardes applicatives ou de bases de données séparées.
