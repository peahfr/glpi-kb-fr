---
id: DEB-014
titre: "Installer une version plus récente d'un logiciel via les backports Debian"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [backports, bookworm-backports, trixie-backports, version récente, -t backports, noyau récent]
systemes: [Debian 12/13]
references: ["https://backports.debian.org"]
maj: 2026-12
---

## Symptômes

La version d'un logiciel dans Debian stable est trop ancienne (nouveau matériel non pris en charge par le noyau, fonctionnalité manquante).

## Diagnostic

Vérifier sur https://backports.debian.org si le paquet existe en backport pour votre version.

## Résolution

1. Ajouter le dépôt (`/etc/apt/sources.list.d/backports.sources`) :

```
Types: deb
URIs: http://deb.debian.org/debian
Suites: trixie-backports
Components: main
Signed-By: /usr/share/keyrings/debian-archive-keyring.gpg
```

2. Installer explicitement depuis les backports (ils ne sont jamais installés par défaut) :

```bash
apt update
apt install -t trixie-backports linux-image-amd64
```

3. Les backports reçoivent des mises à jour, mais avec un suivi de sécurité moins garanti que la branche stable : les limiter aux paquets nécessaires.

Ne pas ajouter les dépôts *testing* ou *sid* sur une stable (risque de casser le système, DEB-003).

## Vérification

`apt-cache policy <paquet>` montre la version installée depuis `trixie-backports`.

## Escalader si

Le logiciel n'existe pas en backport : utiliser le dépôt officiel de l'éditeur ou un conteneur.
