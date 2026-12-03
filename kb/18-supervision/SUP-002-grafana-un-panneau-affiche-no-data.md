---
id: SUP-002
titre: "Grafana : un panneau affiche « No data »"
categorie: "Supervision et observabilité > Grafana"
niveau: N2
faq: false
mots_cles: [Grafana, No data, source de données, requête PromQL, variable de tableau de bord, plage de temps, datasource]
systemes: [Grafana 10+/11+]
references: ["Grafana > Explore", "Query inspector"]
maj: 2026-12
---

## Symptômes

Un ou plusieurs panneaux d'un tableau de bord affichent « No data » ou une erreur.

## Diagnostic

1. **Inspecteur de requête** du panneau (*Inspect > Query*) : la requête renvoie-t-elle des données ? une erreur ?
2. Tester la requête dans **Explore** avec une plage de temps large.
3. Source de données : *Connections > Data sources* > **Save & test**.
4. Variables du tableau de bord (`$instance`, `$job`) : ont-elles des valeurs ? Une valeur obsolète sélectionnée ?

## Causes probables

- Les métriques n'existent plus (exporteur arrêté : SUP-001) ou ont été renommées après une mise à jour d'exporteur (tableau de bord importé pour une ancienne version).
- Étiquettes différentes (`instance` vs `host`) entre le tableau de bord et vos métriques.
- Variable de tableau de bord vide ou source de données renommée.
- Rétention dépassée pour la plage de temps choisie.

## Résolution

1. Rétablir la collecte si la métrique est absente.
2. Adapter la requête aux noms et étiquettes réels (rechercher la métrique dans Explore > *Metrics browser*).
3. Rafraîchir les variables (*Dashboard settings > Variables*), corriger la source de données associée.
4. Tableaux de bord communautaires : vérifier la compatibilité de version avec l'exporteur.

## Vérification

Le panneau affiche des courbes cohérentes avec la réalité.

## Escalader si

La source de données échoue au test (authentification, réseau) : vérifier le service de métriques lui-même.
