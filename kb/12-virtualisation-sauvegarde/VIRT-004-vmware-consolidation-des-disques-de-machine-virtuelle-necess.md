---
id: VIRT-004
titre: "VMware : « Consolidation des disques de machine virtuelle nécessaire »"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N2
faq: false
mots_cles: [VMware, consolidation, snapshot, delta, -00000x.vmdk, vSphere, sauvegarde instantané orphelin]
systemes: [VMware vSphere 7/8]
references: ["vSphere Client > VM > Snapshots > Consolidate"]
maj: 2026-12
---

## Symptômes

Alerte « La consolidation des disques de la machine virtuelle est nécessaire » ; fichiers `-00000x.vmdk` qui grossissent sur le datastore ; VM de plus en plus lente.

## Diagnostic

1. Gestionnaire d'instantanés de la VM : instantanés visibles ? Anciens ?
2. Datastore : présence de fichiers delta alors qu'aucun instantané n'apparaît (instantané orphelin laissé par un logiciel de sauvegarde).
3. Espace libre suffisant sur le datastore pour la consolidation.

## Causes probables

- Logiciel de sauvegarde qui n'a pas pu supprimer son instantané (disque encore monté sur le proxy de sauvegarde en mode *hot-add*).
- Instantané manuel oublié depuis des semaines.

## Résolution

1. Vérifier qu'aucune sauvegarde n'est en cours et que le disque de la VM n'est pas resté attaché au **proxy de sauvegarde** (le détacher sans le supprimer).
2. Clic droit sur la VM > **Snapshots** > **Consolidate** (ou **Delete All Snapshots** si des instantanés sont visibles et inutiles).
3. Grosse consolidation : la lancer en heures creuses ; elle peut figer brièvement la VM.
4. Politique : un instantané n'est pas une sauvegarde, ne pas le conserver plus de 24 à 72 heures.

## Vérification

Plus d'alerte de consolidation ; plus de fichiers delta sur le datastore pour cette VM.

## Escalader si

Échec de consolidation (fichier verrouillé) : identifier l'hôte qui détient le verrou (`vmkfstools -D`) ou ouvrir un dossier auprès du support VMware.
