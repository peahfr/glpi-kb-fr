---
id: DEB-007
titre: "Ubuntu : configurer une adresse IP fixe avec netplan"
categorie: "Debian et Ubuntu > Réseau"
niveau: N2
faq: false
mots_cles: [netplan, IP fixe, adresse statique, netplan apply, netplan try, yaml réseau, Ubuntu Server]
systemes: [Ubuntu 20.04+]
references: ["man netplan", "/etc/netplan/"]
maj: 2026-12
---

## Symptômes

Le serveur Ubuntu doit avoir une adresse IP fixe, ou a perdu son réseau après une modification de netplan.

## Diagnostic

```bash
ip -br a                    # nom de l'interface (ens18, eth0…)
ls /etc/netplan/
networkctl status
```

## Résolution

Fichier `/etc/netplan/01-statique.yaml` (droits `600`, indentation en **espaces** uniquement) :

```yaml
network:
  version: 2
  ethernets:
    ens18:
      dhcp4: false
      addresses: [10.0.10.25/24]
      routes:
        - to: default
          via: 10.0.10.1
      nameservers:
        addresses: [10.0.0.10, 10.0.0.11]
        search: [entreprise.local]
```

Appliquer **en sécurité** à distance : `netplan try` applique la configuration et revient en arrière automatiquement au bout de 120 secondes si vous ne confirmez pas (utile si vous perdez la connexion SSH). Puis `netplan apply`.

Supprimer ou désactiver les autres fichiers qui configurent la même interface (ex. `50-cloud-init.yaml` ; pour empêcher cloud-init de le régénérer : `/etc/cloud/cloud.cfg.d/99-disable-network-config.cfg` avec `network: {config: disabled}`).

`gateway4` est obsolète : utiliser `routes`.

## Vérification

`ip -br a` affiche la nouvelle adresse et `ping` vers la passerelle et un nom DNS fonctionne ; la configuration survit à un redémarrage.

## Escalader si

Réseau perdu sans accès console : passer par la console de l'hyperviseur.
