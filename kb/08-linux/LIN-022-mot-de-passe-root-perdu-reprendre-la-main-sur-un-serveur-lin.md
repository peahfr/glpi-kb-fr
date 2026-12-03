---
id: LIN-022
titre: "Mot de passe root perdu : reprendre la main sur un serveur Linux"
categorie: "Linux > Système"
niveau: N2
faq: false
mots_cles: [mot de passe root perdu, init=/bin/bash, rd.break, GRUB, réinitialiser root, mode secours]
systemes: [Debian, Ubuntu, RHEL]
references: ["Documentation GRUB", "man passwd"]
maj: 2026-12
---

## Symptômes

Plus aucun compte administrateur utilisable sur un serveur (mot de passe root et sudo perdus).

## Diagnostic

Accès à la **console** nécessaire (hyperviseur, iDRAC/iLO, console série cloud). Vérifier si le disque est chiffré (LUKS) : la phrase de passe sera demandée.

## Résolution

**Debian / Ubuntu :**
1. Au menu GRUB, sélectionner l'entrée et appuyer sur `e`.
2. Sur la ligne commençant par `linux`, ajouter à la fin : `init=/bin/bash` ; démarrer avec `Ctrl + X`.
3. Puis :

```bash
mount -o remount,rw /
passwd root
sync
exec /sbin/init        # ou reboot -f
```

**RHEL / Rocky / Alma :**
1. Dans GRUB, `e`, ajouter `rd.break` à la ligne `linux`, `Ctrl + X`.
2. Puis :

```bash
mount -o remount,rw /sysroot
chroot /sysroot
passwd root
touch /.autorelabel      # obligatoire avec SELinux
exit ; exit
```

Machine cloud sans console GRUB : détacher le disque, l'attacher à une autre instance, `chroot` et modifier (ou utiliser la fonction de réinitialisation d'accès du fournisseur : AZ-006, AWS-004).

## Vérification

Connexion root possible ; créer un compte d'administration nominatif avec sudo et documenter l'accès dans le coffre-fort de mots de passe.

## Escalader si

GRUB protégé par mot de passe ou disque chiffré sans phrase de passe connue : procédure de récupération à valider avec la sécurité.
