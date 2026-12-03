---
id: GLPI-008
titre: "GLPI est lent"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [GLPI lent, performances GLPI, OPcache, PHP-FPM, MariaDB, cache, tables volumineuses, logs GLPI, purge]
systemes: [GLPI 10/11/12, PHP 8.2+, MariaDB/MySQL]
references: ["php bin/console system:status", "Configuration > Générale > Performance"]
maj: 2026-12
---

## Symptômes

Pages qui mettent plusieurs secondes à s'afficher, recherches et tableaux de bord lents, surtout aux heures de pointe.

## Diagnostic

1. État général : `sudo -u www-data php bin/console system:status`.
2. *Configuration > Générale > Performance* : OPcache actif et non saturé ? Cache configuré ?
3. Serveur : CPU, mémoire, PHP-FPM saturé (`max_children`, WEB-008), requêtes lentes MariaDB (BDD-003).
4. Taille des tables : journaux (`glpi_logs`), événements, notifications en file, historique de l'inventaire.

## Résolution

1. **OPcache** activé et dimensionné (`opcache.memory_consumption=256`, `opcache.max_accelerated_files=20000`).
2. Configurer un **cache** applicatif (Redis/Memcached selon les options de votre version) plutôt que le cache fichier.
3. Ajuster PHP-FPM au nombre d'utilisateurs simultanés et à la RAM (WEB-008) ; pool dédié si GLPI AI est utilisé (appels longs).
4. MariaDB : `innodb_buffer_pool_size` adapté (50-70 % de la RAM d'un serveur dédié), mise à jour des statistiques.
5. Purger ce qui n'est plus utile selon la politique de rétention : journaux d'événements, historique ancien, notifications envoyées (actions automatiques de nettoyage, paramètres de durée de conservation).
6. Exécuter les actions automatiques en mode CLI (GLPI-003) pour ne pas ralentir la navigation.

## Vérification

Temps d'affichage des pages principales revenus sous la seconde ou deux, mesurés aux heures de pointe.

## Escalader si

Volumétrie très importante (centaines de milliers d'équipements, millions de logs) : séparer base et serveur web, dimensionner en conséquence.
