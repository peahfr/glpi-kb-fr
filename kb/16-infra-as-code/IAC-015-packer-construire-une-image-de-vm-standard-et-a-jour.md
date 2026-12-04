---
id: IAC-015
titre: "Packer : construire une image de VM standard et à jour"
categorie: "Infrastructure as Code > Images"
niveau: N3
faq: false
mots_cles: [Packer, image, template, golden image, vsphere-iso, proxmox-iso, azure-arm, amazon-ebs]
systemes: [Packer, VMware vSphere, Proxmox VE, Azure, AWS]
references: ["https://developer.hashicorp.com/packer/docs"]
maj: 2026-12
---

## Symptômes

Chaque serveur est installé à la main à partir d'un ancien modèle : configurations différentes, mises à jour à rattraper à chaque déploiement.

## Diagnostic

Packer construit une image (modèle de VM, image cloud) de façon **reproductible** à partir d'un fichier de description : installation automatisée, mises à jour, durcissement, puis capture.

## Résolution

1. Choisir le plugin adapté : `vsphere-iso`, `proxmox-iso`, `azure-arm`, `amazon-ebs`.
2. Écrire la description (HCL) : source (ISO ou image de base), installation sans intervention (preseed, kickstart, cloud-init, `autounattend.xml`), puis **provisioners** (scripts shell, PowerShell ou Ansible) pour mettre à jour, installer les agents (supervision, EDR, sauvegarde) et appliquer le durcissement.
3. Généraliser l'image en fin de construction (`cloud-init clean` sous Linux, Sysprep sous Windows : VIRT-012).
4. Commandes :

```bash
packer init .
packer validate .
packer build .
```

5. Versionner la description dans Git et reconstruire l'image chaque mois (correctifs).

## Vérification

Une VM déployée depuis l'image démarre avec un nom et une identité uniques, à jour, avec tous les agents actifs.

## Escalader si

Secrets nécessaires pendant la construction : les injecter par variables sensibles ou depuis un coffre, jamais en clair dans le dépôt.
