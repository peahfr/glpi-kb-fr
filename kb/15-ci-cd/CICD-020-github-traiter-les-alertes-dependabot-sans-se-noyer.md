---
id: CICD-020
titre: "GitHub : traiter les alertes Dependabot sans se noyer"
categorie: "CI/CD > GitHub"
niveau: N2
faq: false
mots_cles: [Dependabot, alertes de sécurité, dépendances vulnérables, dependabot.yml, mise à jour automatique, CVE]
systemes: [GitHub]
references: ["https://docs.github.com/code-security/dependabot"]
maj: 2026-12
---

## Symptômes

L'onglet *Security* d'un dépôt affiche des dizaines d'alertes Dependabot, ou des pull requests de mise à jour s'accumulent sans être traitées.

## Diagnostic

1. Trier par **gravité** et par **exploitabilité** : la dépendance vulnérable est-elle utilisée en production (et non seulement en développement) ? Le code appelle-t-il la fonction vulnérable ?
2. Distinguer les **alertes** (vulnérabilités connues) des **mises à jour de version** (simple fraîcheur).

## Résolution

1. Activer les *Dependabot security updates* : une pull request est proposée pour chaque vulnérabilité corrigeable.
2. Regrouper les mises à jour de version pour réduire le bruit, dans `.github/dependabot.yml` :

```yaml
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/"
    schedule:
      interval: "weekly"
    groups:
      dependances-mineures:
        update-types: ["minor", "patch"]
```

3. Faire tourner la CI (tests) sur chaque pull request avant de fusionner.
4. Fermer une alerte non applicable en indiquant le motif (*risk is tolerable*, *vulnerable code not used*) pour garder une trace.

## Vérification

Plus aucune alerte critique ou haute ouverte depuis plus de 30 jours.

## Escalader si

Vulnérabilité critique sans version corrigée : mesure compensatoire avec la sécurité (SEC-008).
