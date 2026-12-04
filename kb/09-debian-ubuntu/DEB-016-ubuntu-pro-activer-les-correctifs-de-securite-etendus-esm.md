---
id: DEB-016
titre: "Ubuntu Pro : activer les correctifs de sécurité étendus (ESM)"
categorie: "Debian et Ubuntu > Ubuntu"
niveau: N2
faq: false
mots_cles: [Ubuntu Pro, ESM, esm-infra, esm-apps, fin de support, Livepatch, pro attach]
systemes: [Ubuntu LTS]
references: ["https://ubuntu.com/pro", "https://documentation.ubuntu.com/pro-client/"]
maj: 2026-12
---

## Symptômes

`apt` signale que des mises à jour de sécurité sont disponibles via ESM, ou la version LTS installée a dépassé ses 5 ans de support standard.

## Diagnostic

```bash
pro status
lsb_release -a
```

- **esm-infra** : correctifs du dépôt principal au-delà du support standard.
- **esm-apps** : correctifs du dépôt *universe* (beaucoup de paquets courants).
- Ubuntu Pro est gratuit pour un usage personnel sur un petit nombre de machines, payant au-delà pour les entreprises.

## Résolution

1. Obtenir un jeton (compte Ubuntu One / abonnement entreprise).
2. Attacher la machine et activer les services :

```bash
pro attach <jeton>
pro enable esm-infra esm-apps
apt update && apt upgrade
```

3. Optionnel : `pro enable livepatch` pour appliquer certains correctifs du noyau sans redémarrage.
4. Planifier malgré tout la mise à niveau vers une LTS plus récente (DEB-005).

## Vérification

`pro status` affiche les services activés et `apt list --upgradable` ne montre plus de correctifs ESM en attente.

## Escalader si

Parc important de serveurs Ubuntu anciens : comparer le coût de l'abonnement et celui de la migration.
