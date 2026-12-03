---
id: VIRT-011
titre: "VM lente : contention CPU (CPU ready, steal) ou mémoire (ballooning)"
categorie: "Virtualisation et sauvegarde > Performances"
niveau: N3
faq: false
mots_cles: [CPU ready, steal time, ballooning, surallocation, contention, vCPU, esxtop, performance VM]
systemes: [VMware vSphere, Proxmox VE, Hyper-V]
references: ["esxtop (%RDY, %CSTP, MCTLSZ)"]
maj: 2026-12
---

## Symptômes

La VM est lente alors que son propre CPU ne semble pas saturé ; `st` (steal) élevé dans `top` sous Linux.

## Diagnostic

- **VMware** : graphique de performance de la VM > CPU > **Ready** (au-delà de ~5 % par vCPU = contention) ; `esxtop` sur l'hôte : `%RDY`, `%CSTP` (co-ordonnancement : trop de vCPU), `MCTLSZ` (ballooning), `SWCUR` (swap de l'hôte).
- **Proxmox / KVM** : charge de l'hôte, `st` dans les VM Linux, pression mémoire sur l'hôte (`free -h`, KSM, ballooning).
- **Hyper-V** : compteurs *Hyper-V Hypervisor Logical Processor* (% Total Run Time) et *Virtual Processor Wait Time*.

## Causes probables

- Hôte surchargé (trop de vCPU par cœur physique).
- VM avec trop de vCPU (une VM à 16 vCPU attend que 16 cœurs soient libres en même temps).
- Mémoire de l'hôte surallouée : ballooning, compression, swap de l'hôte.

## Résolution

1. **Réduire** le nombre de vCPU des VM surdimensionnées (souvent plus efficace qu'en ajouter).
2. Répartir la charge : migrer des VM vers un hôte moins chargé (DRS, migration à chaud).
3. Mémoire : réserver la RAM des VM critiques, éviter la surallocation au-delà de ce que l'hôte peut absorber, ajouter de la RAM aux hôtes.
4. Vérifier la configuration BIOS des hôtes (profil d'alimentation « performances »).

## Vérification

CPU Ready / steal revenus sous les seuils et temps de réponse applicatifs normaux.

## Escalader si

Le cluster manque structurellement de capacité : planification de capacité (ajout d'hôtes).
