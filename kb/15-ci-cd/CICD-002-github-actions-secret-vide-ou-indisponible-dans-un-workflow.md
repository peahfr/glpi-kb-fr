---
id: CICD-002
titre: "GitHub Actions : secret vide ou indisponible dans un workflow"
categorie: "CI/CD > GitHub Actions"
niveau: N3
faq: false
mots_cles: [secrets GitHub, secret vide, environment secrets, fork pull request, pull_request_target, required reviewers]
systemes: [GitHub Actions]
references: ["Documentation GitHub : using secrets in GitHub Actions"]
maj: 2026-12
---

## Symptômes

Une étape échoue parce qu'un secret est vide (`Error: Input required and not supplied`, authentification refusée), alors que le secret existe.

## Diagnostic

1. Le secret est-il défini au bon niveau (organisation, dépôt, **environnement**) et accessible à ce dépôt (politique d'accès des secrets d'organisation) ?
2. Le job référence-t-il l'environnement qui porte le secret (`environment: production`) ?
3. Le workflow s'exécute-t-il sur une **pull request venant d'un fork** ? Les secrets n'y sont volontairement pas transmis.
4. Le nom est-il exact (sensible à la casse dans l'interface : `secrets.REGISTRY_TOKEN`) ?
5. Workflow réutilisable : les secrets doivent être passés explicitement (`secrets: inherit` ou liste).

## Résolution

1. Ajouter `environment: <nom>` au job, ou déplacer le secret au bon niveau.
2. Passer les secrets aux workflows appelés : `secrets: inherit`.
3. PR de forks : ne pas contourner avec `pull_request_target` + checkout du code de la PR (faille connue : exécution de code non fiable avec les secrets). Exécuter les étapes nécessitant des secrets après fusion, ou après validation manuelle.
4. Préférer la fédération **OIDC** vers le cloud plutôt que des secrets longue durée (CICD-014).

## Vérification

L'étape s'authentifie correctement ; le secret apparaît masqué (`***`) dans les journaux.

## Escalader si

Un secret a été affiché en clair dans un journal : le révoquer immédiatement (CICD-010).
