---
id: LIN-010
titre: "Ajouter ou ajuster l'espace d'échange (swap)"
categorie: "Linux > Performances"
niveau: N2
faq: false
mots_cles: [swap, swapfile, mkswap, swappiness, mémoire virtuelle, zram]
systemes: [Debian, Ubuntu, RHEL]
references: ["man mkswap", "man swapon"]
maj: 2026-12
---

## Symptômes

Serveur sans swap qui subit l'OOM killer au moindre pic, ou au contraire serveur qui « swappe » en permanence et devient très lent.

## Diagnostic

```bash
swapon --show
free -h
vmstat 5 5            # colonnes si/so : pages échangées par seconde (doivent rester proches de 0)
cat /proc/sys/vm/swappiness
```

## Résolution

**Créer un fichier d'échange de 2 Go :**

```bash
fallocate -l 2G /swapfile        # sur Btrfs/XFS ancien, utiliser dd if=/dev/zero of=/swapfile bs=1M count=2048
chmod 600 /swapfile
mkswap /swapfile
swapon /swapfile
echo '/swapfile none swap sw 0 0' >> /etc/fstab
```

**Réduire la tendance à swapper** (serveurs de base de données, applicatifs) :

```bash
echo 'vm.swappiness=10' > /etc/sysctl.d/90-swappiness.conf
sysctl --system
```

Si le serveur swappe en continu (`si`/`so` élevés), le swap n'est pas la solution : il manque de la RAM (LIN-009).

## Vérification

`swapon --show` liste le swap ; il est toujours actif après redémarrage.

## Escalader si

Swap fortement utilisé de manière permanente : demande d'ajout de mémoire.
