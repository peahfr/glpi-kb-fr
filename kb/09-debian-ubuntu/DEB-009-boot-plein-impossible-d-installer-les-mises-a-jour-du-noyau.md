---
id: DEB-009
titre: "/boot plein : impossible d'installer les mises à jour du noyau"
categorie: "Debian et Ubuntu > Maintenance"
niveau: N2
faq: false
mots_cles: [/boot plein, anciens noyaux, linux-image, autoremove, No space left /boot, initramfs]
systemes: [Debian, Ubuntu]
references: ["man apt"]
maj: 2026-12
---

## Symptômes

Les mises à jour échouent avec `No space left on device` lors de la génération de l'initramfs ; `/boot` est à 100 %.

## Diagnostic

```bash
df -h /boot
uname -r                                       # noyau en cours (NE PAS le supprimer)
dpkg -l 'linux-image-*' | grep ^ii
```

## Résolution

1. Méthode normale : `apt autoremove --purge` (garde le noyau courant et le précédent).
2. Si apt est bloqué par le manque de place : supprimer un ancien noyau à la main (jamais celui de `uname -r` ni le plus récent) :

```bash
dpkg --purge linux-image-6.1.0-18-amd64
apt -f install
apt autoremove --purge
```

3. Si même `dpkg --purge` échoue : déplacer temporairement un ancien `initrd.img-*` hors de `/boot` (le noyau correspondant ne doit pas être celui en cours), terminer la réparation, puis supprimer le paquet.
4. Prévention : activer `Remove-Unused-Kernel-Packages` dans unattended-upgrades (DEB-006), et prévoir au moins 1 Go pour `/boot` à l'installation.

## Vérification

`df -h /boot` sous 70 % et `apt upgrade` se termine sans erreur.

## Escalader si

`/boot` de 250 Mo hérité d'une ancienne installation : planifier un redimensionnement ou une réinstallation.
