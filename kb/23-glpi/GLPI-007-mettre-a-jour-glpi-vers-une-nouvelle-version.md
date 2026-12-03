---
id: GLPI-007
titre: "Mettre à jour GLPI vers une nouvelle version"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [mise à jour GLPI, db:update, migration GLPI 11, sauvegarde GLPI, plugins compatibles, maintenance mode, PHP requis]
systemes: [GLPI 10 → 11 → 12]
references: ["php bin/console db:update", "php bin/console glpi:system:check_requirements"]
maj: 2026-12
---

## Symptômes

Une nouvelle version de GLPI est disponible (fonctionnalités, correctifs de sécurité), ou un plugin exige une version plus récente.

## Diagnostic

1. Lire les notes de version et la documentation de mise à niveau (prérequis PHP, extensions, changements de structure des dossiers).
2. **Compatibilité des plugins** avec la version cible (sinon ils seront désactivés).
3. Vérifier les prérequis : `php bin/console glpi:system:check_requirements`.

## Résolution

1. **Sauvegarder** : base de données (BDD-004), dossiers `files/`, `config/`, `plugins/` (et `marketplace/`), ou instantané de la VM.
2. Activer le mode maintenance (*Configuration > Générale*) ou prévenir les utilisateurs.
3. Remplacer les fichiers de l'application par ceux de la nouvelle version **en conservant** `files/`, `config/` et les plugins compatibles (suivre la structure documentée, qui peut changer d'une version majeure à l'autre, ex. dossier `public/` comme racine web).
4. Mettre à jour la base en ligne de commande :

```bash
sudo -u www-data php bin/console db:update
sudo -u www-data php bin/console db:check_schema_integrity   # contrôle facultatif, selon la version
```

5. Mettre à jour/réactiver les plugins, vider les caches (`php bin/console cache:clear`), retirer le mode maintenance.
6. Tester : connexion, création de ticket, notifications, collecteur, inventaire.

## Vérification

*Configuration > Générale > Système* affiche la nouvelle version ; les tests fonctionnels passent.

## Escalader si

Échec de migration de la base : restaurer la sauvegarde et analyser le journal avant de recommencer sur une copie de test.
