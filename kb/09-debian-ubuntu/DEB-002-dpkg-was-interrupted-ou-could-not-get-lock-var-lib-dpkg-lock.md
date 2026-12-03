---
id: DEB-002
titre: "« dpkg was interrupted » ou « Could not get lock /var/lib/dpkg/lock »"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [dpkg was interrupted, dpkg --configure -a, Could not get lock, lock-frontend, unattended-upgrades, apt verrouillé]
systemes: [Debian, Ubuntu]
references: ["man dpkg", "man fuser"]
maj: 2026-12
---

## Symptômes

- `E: dpkg was interrupted, you must manually run 'dpkg --configure -a' to correct the problem.`
- `E: Could not get lock /var/lib/dpkg/lock-frontend. It is held by process 1234 (unattended-upgr)`

## Diagnostic

```bash
ps aux | grep -E "apt|dpkg|unattended" | grep -v grep
fuser -v /var/lib/dpkg/lock-frontend /var/lib/dpkg/lock
```

## Résolution

**Verrou détenu par un processus actif** (souvent `unattended-upgrades` au démarrage) : **attendre** qu'il se termine. Ne pas supprimer les fichiers de verrou et ne pas tuer le processus pendant qu'il installe : cela laisse des paquets à moitié configurés.

**Installation interrompue** (coupure, SSH perdu, processus tué) :

```bash
dpkg --configure -a
apt-get install -f            # répare les dépendances incomplètes
apt-get update && apt-get upgrade
```

**Verrou orphelin** (aucun processus apt/dpkg en cours, confirmé par `fuser`) : alors seulement, supprimer les verrous puis réparer :

```bash
rm /var/lib/dpkg/lock-frontend /var/lib/dpkg/lock /var/cache/apt/archives/lock /var/lib/apt/lists/lock
dpkg --configure -a
```

Pour les longues opérations à distance, travailler dans `tmux` ou `screen` pour survivre à une coupure SSH.

## Vérification

`apt-get check` ne renvoie aucune erreur.

## Escalader si

Un paquet échoue systématiquement dans son script post-installation : lire son erreur exacte (`dpkg --configure -a` en verbeux) et traiter la cause (DEB-003).
