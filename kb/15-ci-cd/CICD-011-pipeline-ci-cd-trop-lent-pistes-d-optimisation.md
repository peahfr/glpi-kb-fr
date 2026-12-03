---
id: CICD-011
titre: "Pipeline CI/CD trop lent : pistes d'optimisation"
categorie: "CI/CD > Performances"
niveau: N3
faq: false
mots_cles: [pipeline lent, parallélisation, needs, matrix, rules changes, tests lents, temps de build, DAG]
systemes: [GitHub Actions, GitLab CI]
references: ["Documentation GitLab : needs", "Documentation GitHub : matrix"]
maj: 2026-12
---

## Symptômes

Les développeurs attendent 20 à 40 minutes chaque pipeline, ce qui ralentit les revues et les mises en production.

## Diagnostic

Repérer les étapes les plus longues (vue des durées par job), et distinguer : téléchargement de dépendances, build, tests, attente de runner.

## Résolution

1. **Cache** des dépendances (CICD-006) et des couches Docker (CICD-007).
2. **Paralléliser** : jobs indépendants en parallèle, tests découpés en plusieurs jobs (`matrix` GitHub, `parallel:` GitLab).
3. **Graphe de dépendances** plutôt que des étapes strictement séquentielles (`needs:` dans GitLab et GitHub).
4. N'exécuter que ce qui est concerné : `paths` (GitHub) / `rules: changes:` (GitLab) pour les monodépôts.
5. Annuler les pipelines obsolètes quand un nouveau commit arrive (`concurrency` avec `cancel-in-progress: true` sur GitHub ; `interruptible: true` sur GitLab).
6. Runners plus puissants ou plus nombreux si l'attente de runner domine.
7. Traiter les tests lents ou instables (tests « flaky » à corriger plutôt qu'à relancer).

## Vérification

Durée médiane du pipeline réduite et mesurée dans le temps.

## Escalader si

Coût des runners hébergés en forte hausse : arbitrer entre runners auto-hébergés et optimisation.
