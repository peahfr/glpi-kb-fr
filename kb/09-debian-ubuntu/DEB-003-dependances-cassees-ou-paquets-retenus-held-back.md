---
id: DEB-003
titre: "Dépendances cassées ou paquets retenus (held back)"
categorie: "Debian et Ubuntu > APT"
niveau: N2
faq: false
mots_cles: [dépendances non satisfaites, unmet dependencies, held back, apt --fix-broken, paquets cassés, apt full-upgrade]
systemes: [Debian, Ubuntu]
references: ["man apt", "apt-cache policy"]
maj: 2026-12
---

## Symptômes

`The following packages have unmet dependencies`, `You might want to run 'apt --fix-broken install'`, ou `The following packages have been kept back`.

## Diagnostic

```bash
apt-cache policy <paquet>        # version installée, candidate, et dépôt d'origine
apt list --upgradable
grep -r "" /etc/apt/sources.list /etc/apt/sources.list.d/   # mélange de versions ?
apt-mark showhold                # paquets volontairement bloqués
```

## Causes probables

- **Mélange de dépôts** (testing/sid sur une stable, PPA, dépôt d'une autre version d'Ubuntu).
- Paquet `.deb` installé manuellement avec des dépendances absentes.
- « Kept back » : la mise à jour nécessite d'installer ou supprimer d'autres paquets (comportement normal de `apt upgrade`), ou mise à jour progressive (*phased updates*) sur Ubuntu.

## Résolution

1. Réparer : `apt --fix-broken install`.
2. Paquets retenus : `apt full-upgrade` (lire la liste des suppressions avant de confirmer), ou installer explicitement le paquet retenu : `apt install <paquet>`.
3. Retirer les dépôts incompatibles, puis revenir aux versions officielles (`apt-cache policy`, `apt install paquet=version`).
4. Sur Ubuntu, les *phased updates* arrivent d'elles-mêmes en quelques jours : inutile de forcer.

## Vérification

`apt-get check` et `apt upgrade` ne signalent plus d'anomalie.

## Escalader si

Système devenu un mélange de versions (« FrankenDebian ») : planifier une réinstallation propre plutôt qu'une réparation risquée.
