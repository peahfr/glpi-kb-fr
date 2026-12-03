---
id: DEB-012
titre: "Bloquer la mise à jour d'un paquet (apt-mark hold)"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [apt-mark hold, bloquer paquet, épinglage, pinning, version figée, apt preferences]
systemes: [Debian, Ubuntu]
references: ["man apt-mark", "man apt_preferences"]
maj: 2026-12
---

## Symptômes

Une application exige une version précise d'un paquet (PHP, base de données, Kubernetes, pilote) et ne doit pas être mise à jour automatiquement.

## Diagnostic

```bash
apt-cache policy kubelet
apt-mark showhold
```

## Résolution

1. Bloquer / débloquer :

```bash
apt-mark hold kubelet kubeadm kubectl
apt-mark unhold kubelet kubeadm kubectl
```

2. Épinglage plus fin (rester sur une branche de version) avec `/etc/apt/preferences.d/php` :

```
Package: php8.2*
Pin: version 8.2.*
Pin-Priority: 1001
```

3. Documenter tout blocage (dans GLPI, sur la fiche du serveur) avec la raison et la date de revue : un paquet bloqué ne reçoit plus les correctifs de sécurité.

## Vérification

`apt list --upgradable` montre le paquet mais `apt upgrade` ne le modifie pas.

## Escalader si

Paquet bloqué depuis longtemps avec des failles connues : planifier la montée de version applicative.
