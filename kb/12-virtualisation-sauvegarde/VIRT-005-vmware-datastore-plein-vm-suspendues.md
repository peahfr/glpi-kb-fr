---
id: VIRT-005
titre: "VMware : datastore plein, VM suspendues"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N2
faq: false
mots_cles: [datastore plein, VM suspendue, There is no more space for virtual disk, vmdk thin, swap vswp, Storage vMotion]
systemes: [VMware vSphere 7/8]
references: ["vSphere Client > Datastores"]
maj: 2026-12
---

## Symptômes

VM figées avec le message « There is no more space for virtual disk… You might be able to continue this session by freeing disk space », ou impossibilité de démarrer une VM (fichier d'échange `.vswp` non créable).

## Diagnostic

1. Capacité et espace libre des datastores (vSphere Client > Stockage).
2. Fichiers les plus volumineux : instantanés (VIRT-004), disques *thin* qui ont grossi, ISO, anciennes VM, fichiers `.vswp` (taille = RAM non réservée de la VM).

## Résolution

1. Libérer rapidement : supprimer ou consolider les instantanés, déplacer les ISO, supprimer les VM obsolètes (après validation).
2. Répondre **Réessayer** au message de la VM suspendue une fois l'espace libéré.
3. Déplacer des VM vers un autre datastore à chaud (**Storage vMotion** / *Migrer > Modifier uniquement le stockage*).
4. Agrandir le LUN côté baie puis le datastore (*Augmenter*).
5. Récupérer l'espace des disques thin : UNMAP automatique sur VMFS 6 + `fstrim`/« optimiser » dans les invités.
6. Configurer des alarmes de datastore à 75 % et 85 % et éviter de surallouer sans surveillance.

## Vérification

Les VM reprennent ; espace libre supérieur à 20 %.

## Escalader si

Baie de stockage pleine elle-même : extension de capacité nécessaire.
