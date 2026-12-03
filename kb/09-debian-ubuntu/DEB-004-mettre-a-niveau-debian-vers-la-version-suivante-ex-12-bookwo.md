---
id: DEB-004
titre: "Mettre à niveau Debian vers la version suivante (ex. 12 Bookworm → 13 Trixie)"
categorie: "Debian et Ubuntu > Mises à niveau de version"
niveau: N2
faq: false
mots_cles: [mise à niveau Debian, bookworm, trixie, dist-upgrade, full-upgrade, release notes, montée de version]
systemes: [Debian 12, Debian 13]
references: ["Notes de publication Debian (chapitre « Mise à niveau »)"]
maj: 2026-12
---

## Symptômes

Un serveur Debian doit passer à la version stable suivante (fin de support de l'ancienne, nouvelles versions de logiciels).

## Diagnostic

1. Lire les **notes de publication** de la nouvelle version (problèmes connus, paquets retirés, changements de comportement).
2. **Sauvegarde ou instantané** de la VM obligatoire.
3. Système à jour et sain : `apt update && apt full-upgrade`, `apt-get check`, `dpkg --audit`.
4. Paquets hors Debian : `apt list '~o'` (obsolètes / locaux) et dépôts tiers à désactiver.
5. Espace libre suffisant sur `/` et `/var` (plusieurs Go).

## Résolution

```bash
# Dans tmux/screen ou sur la console (pas une simple session SSH)
sed -i 's/bookworm/trixie/g' /etc/apt/sources.list /etc/apt/sources.list.d/*.list /etc/apt/sources.list.d/*.sources 2>/dev/null
apt update
apt upgrade --without-new-pkgs      # mise à niveau minimale d'abord
apt full-upgrade                    # puis complète
```

Pendant la mise à niveau, lorsqu'un fichier de configuration modifié localement est proposé, choisir en connaissance de cause (le plus sûr : **conserver la version locale** puis comparer avec `*.dpkg-dist`).

Puis : `reboot`, vérifier les services, nettoyer : `apt autoremove --purge` et réactiver les dépôts tiers dans leur version compatible.

## Vérification

`cat /etc/debian_version` et `lsb_release -a` affichent la nouvelle version ; `systemctl --failed` est vide.

## Escalader si

Serveur critique sans environnement de test : faire la mise à niveau d'abord sur un clone.
