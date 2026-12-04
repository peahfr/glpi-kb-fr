---
id: VIRT-018
titre: "Proxmox : mettre à niveau un cluster vers une nouvelle version majeure"
categorie: "Virtualisation et sauvegarde > Proxmox"
niveau: N3
faq: false
mots_cles: [Proxmox, mise à niveau, version majeure, pve8to9, cluster, Debian, Ceph]
systemes: [Proxmox VE 8 → 9]
references: ["https://pve.proxmox.com/wiki/Upgrade_from_8_to_9"]
maj: 2026-12
---

## Symptômes

Le cluster tourne sur une version majeure précédente de Proxmox VE, dont la fin de support approche.

## Diagnostic

1. Version actuelle : `pveversion -v`. Être d'abord sur la **dernière** version mineure de la branche actuelle.
2. Lancer l'outil de vérification fourni (pour 8 → 9) :

```bash
pve8to9 --full
```

Il signale les problèmes bloquants (dépôts, paquets, configuration, Ceph).

3. Lire la page officielle de mise à niveau : changements de version de Debian, de noyau, et points d'attention connus.

## Résolution

1. Sauvegardes à jour de toutes les VM et de la configuration (`/etc/pve`).
2. Cluster : un **nœud à la fois** ; migrer ses VM vers les autres nœuds, mettre à niveau, redémarrer, vérifier, puis passer au suivant.
3. Ceph : le mettre à niveau vers la version supportée **avant** Proxmox, en suivant sa procédure propre.
4. Mettre à jour les dépôts vers la nouvelle version de Debian et de Proxmox, puis `apt update && apt dist-upgrade`.
5. Relancer `pve8to9` après chaque nœud.

## Vérification

`pveversion` affiche la nouvelle version sur tous les nœuds, le quorum est correct (`pvecm status`) et les VM tournent.

## Escalader si

Matériel non supporté par le nouveau noyau (carte réseau, contrôleur) : tester d'abord sur un nœud non critique.
