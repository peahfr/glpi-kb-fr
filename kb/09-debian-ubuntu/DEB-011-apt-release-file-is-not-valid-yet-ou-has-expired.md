---
id: DEB-011
titre: "APT : « Release file is not valid yet » ou « has expired »"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [Release file is not valid yet, is expired, apt update erreur date, archive.debian.org, version obsolète, Valid-Until]
systemes: [Debian, Ubuntu]
references: ["man apt.conf"]
maj: 2026-12
---

## Symptômes

- `E: Release file for … is not valid yet (invalid for another 3h 12min)`
- `E: Release file for … is expired (invalid since 45d)`
- `404 Not Found` sur les dépôts d'une ancienne version.

## Diagnostic

1. « Not valid yet » → l'**horloge** du serveur est en retard : `timedatectl`.
2. « Expired » → l'horloge est en avance, ou un miroir local/proxy de cache n'est plus mis à jour.
3. 404 → la version n'est plus supportée et ses dépôts ont été déplacés vers les archives.

## Résolution

1. Corriger l'heure (LIN-016), puis `apt update`.
2. Miroir ou proxy de cache (apt-cacher-ng) obsolète : vérifier sa synchronisation.
3. Version en fin de vie (dernier recours, en attendant une mise à niveau) : pointer vers `http://archive.debian.org/debian` (Debian) ou `old-releases.ubuntu.com` (Ubuntu). Ces dépôts ne reçoivent **plus aucun correctif de sécurité** : planifier la mise à niveau (DEB-004, DEB-005).

Ne pas désactiver la vérification de date (`Acquire::Check-Valid-Until=false`) sauf cas d'archive documenté.

## Vérification

`apt update` se termine sans erreur.

## Escalader si

Serveur en version non supportée exposé sur Internet : risque de sécurité à remonter.
