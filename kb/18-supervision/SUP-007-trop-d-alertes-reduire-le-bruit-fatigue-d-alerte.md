---
id: SUP-007
titre: "Trop d'alertes : réduire le bruit (fatigue d'alerte)"
categorie: "Supervision et observabilité > Alertes"
niveau: N2
faq: false
mots_cles: [fatigue d'alerte, bruit, faux positifs, seuils, for, regroupement, symptômes, SLO, astreinte]
systemes: [Prometheus, Zabbix, Datadog, Grafana]
references: ["Principes SRE : alerter sur les symptômes"]
maj: 2026-12
---

## Symptômes

Des dizaines d'alertes par jour que plus personne ne lit ; les vraies pannes passent inaperçues ; astreinte épuisante.

## Diagnostic

Extraire les alertes des 30 derniers jours et classer : combien ont donné lieu à une action ? Combien se sont résolues seules en quelques minutes ? Lesquelles se répètent ?

## Résolution

1. **Une alerte doit exiger une action** ; sinon la transformer en indicateur de tableau de bord ou en rapport.
2. Alerter sur les **symptômes** visibles par les utilisateurs (site indisponible, taux d'erreur, latence) plutôt que sur chaque cause possible (CPU à 85 %).
3. Ajouter une durée (`for: 10m` / période de déclenchement) pour ignorer les pics brefs.
4. Seuils prédictifs plutôt que fixes (SUP-005).
5. **Regrouper** et dédupliquer (Alertmanager `group_by`, dépendances Zabbix : un routeur en panne ne doit pas générer une alerte par serveur derrière lui).
6. Niveaux de gravité : seules les alertes critiques réveillent l'astreinte ; le reste va dans un canal traité en heures ouvrées.
7. Revue mensuelle des alertes avec l'équipe ; chaque alerte a un lien vers sa fiche de procédure (*runbook*) — idéalement une fiche de cette base GLPI.

## Vérification

Volume d'alertes réduit, et chaque alerte reçue mène à une action documentée.

## Escalader si

Besoin de définir des objectifs de niveau de service (SLO) avec les métiers : démarche à porter avec les responsables d'applications.
