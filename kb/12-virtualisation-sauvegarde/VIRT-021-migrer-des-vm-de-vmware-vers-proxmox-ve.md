---
id: VIRT-021
titre: "Migrer des VM de VMware vers Proxmox VE"
categorie: "Virtualisation et sauvegarde > Proxmox"
niveau: N3
faq: false
mots_cles: [migration VMware Proxmox, import ESXi, VirtIO, pilotes, VMware Tools, Broadcom]
systemes: [Proxmox VE 8.2+ / 9, VMware ESXi 7 / 8]
references: ["https://pve.proxmox.com/wiki/Migrate_to_Proxmox_VE"]
maj: 2026-12
---

## Symptômes

L'organisation souhaite quitter VMware (changements de licence) et migrer ses VM vers Proxmox VE.

## Diagnostic

1. Inventaire des VM : système, taille des disques, criticité, dépendances.
2. Vérifier les systèmes invités supportés et le besoin de pilotes **VirtIO** (Windows n'en dispose pas nativement).
3. Proxmox VE propose un **assistant d'importation** depuis ESXi (depuis la version 8.2) : ajouter le serveur ESXi comme stockage de type *ESXi*.

## Résolution

1. Windows : avant la migration, installer les pilotes et l'agent VirtIO (ISO `virtio-win`) dans la VM, et noter sa configuration IP (la carte réseau changera).
2. Arrêter la VM source, lancer l'importation (choix du stockage cible, du bus disque, du réseau).
3. Premier démarrage : si Windows ne démarre pas en VirtIO SCSI, démarrer en SATA, installer le pilote, puis rebasculer.
4. Désinstaller VMware Tools, installer l'agent QEMU, reconfigurer l'adresse IP.
5. Migrer par vagues, en commençant par des VM peu critiques ; garder la VM source arrêtée quelques jours avant suppression.

## Vérification

La VM fonctionne sur Proxmox avec les pilotes VirtIO, l'agent QEMU répond, et elle est intégrée aux sauvegardes (VIRT-017).

## Escalader si

Applications licenciées sur l'identifiant matériel : prévoir la réactivation avec l'éditeur.
