---
id: LIN-034
titre: "Le serveur démarre en mode urgence (emergency mode) à cause de /etc/fstab"
categorie: "Linux > Démarrage"
niveau: N2
faq: false
mots_cles: [emergency mode, mode urgence, fstab, montage, nofail, Give root password for maintenance, démarrage]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux]
references: ["https://www.freedesktop.org/software/systemd/man/latest/systemd.mount.html"]
maj: 2026-12
---

## Symptômes

Au démarrage : « You are in emergency mode... Give root password for maintenance » ; le serveur n'est plus joignable en SSH.

## Diagnostic

Depuis la console (hyperviseur, iDRAC/iLO) :

```bash
journalctl -xb | grep -iE "mount|fstab|dependency"
cat /etc/fstab
lsblk -f
```

## Causes probables

- Disque ou partage réseau déclaré dans `fstab` absent (disque retiré, UUID changé après une restauration, NAS injoignable).
- Faute de frappe dans `/etc/fstab` (champ manquant, mauvais type).
- Système de fichiers à réparer.

## Résolution

1. Saisir le mot de passe root (si le compte root est verrouillé, démarrer en mode récupération ou ajouter `systemd.unit=rescue.target` à la ligne du noyau dans GRUB).
2. Remonter la racine en écriture si nécessaire : `mount -o remount,rw /`.
3. Corriger la ligne fautive (UUID exact via `blkid`), ou la commenter temporairement.
4. Pour les volumes non indispensables au démarrage (disques de données, partages réseau), ajouter `nofail` (et `_netdev` pour le réseau) aux options.
5. Tester : `mount -a` sans erreur, puis `systemctl daemon-reload` et redémarrer.

## Vérification

Le serveur démarre normalement et les volumes sont montés (`findmnt`).

## Escalader si

`mount -a` signale un système de fichiers corrompu : réparation hors ligne (`fsck` sur un volume démonté), après sauvegarde si possible.
