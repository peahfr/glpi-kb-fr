---
id: DEB-018
titre: "Ubuntu : cloud-init écrase la configuration réseau ou le nom d'hôte"
categorie: "Debian et Ubuntu > Ubuntu"
niveau: N2
faq: false
mots_cles: [cloud-init, netplan, hostname, configuration écrasée, 50-cloud-init.yaml, VM, template]
systemes: [Ubuntu Server, VM issues de modèles cloud]
references: ["https://cloudinit.readthedocs.io"]
maj: 2026-12
---

## Symptômes

Après un redémarrage, l'adresse IP ou le nom d'hôte modifiés reviennent à leur ancienne valeur.

## Diagnostic

1. cloud-init est-il actif ? `cloud-init status`.
2. Fichier réseau généré : `/etc/netplan/50-cloud-init.yaml` (il est régénéré par cloud-init).
3. Option de nom d'hôte : `grep -r preserve_hostname /etc/cloud/`.

## Résolution

1. Désactiver la gestion du réseau par cloud-init :

```bash
echo "network: {config: disabled}" > /etc/cloud/cloud.cfg.d/99-disable-network-config.cfg
```

puis placer la configuration dans un fichier netplan dédié (DEB-007) et appliquer `netplan apply`.

2. Conserver le nom d'hôte : dans `/etc/cloud/cloud.cfg`, `preserve_hostname: true`, puis `hostnamectl set-hostname srv-app01`.
3. Si la machine n'est pas dans un cloud et n'utilise pas cloud-init, le désactiver complètement : `touch /etc/cloud/cloud-init.disabled`.
4. Modèles de VM : réinitialiser cloud-init avant de convertir en modèle (`cloud-init clean`), sinon chaque clone reprend les mêmes informations.

## Vérification

Après redémarrage, l'adresse et le nom d'hôte restent ceux configurés.

## Escalader si

VM dans un cloud public : modifier plutôt les métadonnées de l'instance ou le *user-data*, qui font foi.
