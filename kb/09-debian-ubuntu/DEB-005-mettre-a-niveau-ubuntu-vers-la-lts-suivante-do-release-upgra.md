---
id: DEB-005
titre: "Mettre à niveau Ubuntu vers la LTS suivante (do-release-upgrade)"
categorie: "Debian et Ubuntu > Mises à niveau de version"
niveau: N2
faq: false
mots_cles: [do-release-upgrade, Ubuntu LTS, 22.04, 24.04, mise à niveau Ubuntu, Please install all available updates]
systemes: [Ubuntu 22.04, Ubuntu 24.04]
references: ["man do-release-upgrade", "/var/log/dist-upgrade/"]
maj: 2026-12
---

## Symptômes

Un serveur Ubuntu LTS doit passer à la LTS suivante.

## Diagnostic

1. Instantané ou sauvegarde de la machine.
2. Système entièrement à jour : `apt update && apt full-upgrade && reboot`.
3. Les mises à niveau LTS → LTS ne sont proposées qu'à partir de la première version ponctuelle (ex. 24.04.1) ; sinon, `do-release-upgrade` indique qu'aucune version n'est disponible.
4. Vérifier `/etc/update-manager/release-upgrades` : `Prompt=lts`.

## Résolution

```bash
apt install update-manager-core
do-release-upgrade            # lancé en SSH, il ouvre un second démon SSH de secours sur le port 1022
```

- Accepter la désactivation des PPA tiers (à réactiver ensuite dans leur version compatible).
- Pour les fichiers de configuration modifiés, conserver la version locale par défaut et comparer après coup.
- Redémarrer à la fin.

En cas d'échec, les journaux sont dans `/var/log/dist-upgrade/` (`main.log`, `apt.log`).

## Vérification

`lsb_release -a` affiche la nouvelle version, les services démarrent (`systemctl --failed` vide).

## Escalader si

Échec en cours de route avec un système instable : restaurer l'instantané plutôt que réparer à chaud.
