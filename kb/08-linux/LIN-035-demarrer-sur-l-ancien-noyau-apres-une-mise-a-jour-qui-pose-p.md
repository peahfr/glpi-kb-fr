---
id: LIN-035
titre: "Démarrer sur l'ancien noyau après une mise à jour qui pose problème"
categorie: "Linux > Démarrage"
niveau: N2
faq: false
mots_cles: [noyau, kernel, GRUB, kernel panic, ancien noyau, grubby, grub-set-default]
systemes: [Debian, Ubuntu, RHEL, Rocky Linux]
references: ["https://www.gnu.org/software/grub/manual/grub/grub.html"]
maj: 2026-12
---

## Symptômes

Après une mise à jour du noyau, le serveur ne démarre plus (*kernel panic*), perd une carte réseau ou un pilote de stockage.

## Diagnostic

1. Depuis la console, au menu GRUB, choisir *Options avancées* (Debian/Ubuntu) ou l'entrée précédente (RHEL) pour démarrer sur l'ancien noyau.
2. Une fois démarré : `uname -r` (noyau en cours), `journalctl -b -1 -p err` (erreurs du démarrage raté).

## Résolution

1. Fixer temporairement l'ancien noyau par défaut :
   - RHEL et dérivés : `grubby --info=ALL` puis `grubby --set-default /boot/vmlinuz-<version>` ;
   - Debian/Ubuntu : dans `/etc/default/grub`, `GRUB_DEFAULT=saved`, puis `update-grub` et `grub-set-default "<titre exact de l'entrée>"`.
2. Identifier la cause : module tiers non recompilé (DKMS, pilote propriétaire), bug connu du noyau.
3. Bloquer la mise à jour du noyau le temps de la correction (DEB-012 ou `dnf versionlock`), puis revenir au noyau récent une fois corrigé.
4. Garder plusieurs noyaux installés (ne pas purger le précédent juste après une mise à jour).

## Vérification

Le serveur redémarre sur le noyau choisi ; après correction, il démarre sur le dernier noyau.

## Escalader si

Aucun noyau ne démarre : démarrage sur un média de secours et chroot pour réparer GRUB et l'initramfs.
