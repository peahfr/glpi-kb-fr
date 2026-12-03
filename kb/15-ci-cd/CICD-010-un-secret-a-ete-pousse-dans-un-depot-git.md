---
id: CICD-010
titre: "Un secret a été poussé dans un dépôt Git"
categorie: "CI/CD > Sécurité"
niveau: N3
faq: false
mots_cles: [secret commité, fuite de secret, mot de passe dans git, clé API exposée, git filter-repo, secret scanning, gitleaks, rotation]
systemes: [Git, GitHub, GitLab]
references: ["git filter-repo", "gitleaks"]
maj: 2026-12
---

## Symptômes

Une clé API, un mot de passe ou une clé privée a été commité (alerte de *secret scanning*, découverte lors d'une revue).

## Diagnostic

Considérer le secret comme **compromis** dès qu'il a été poussé, même dans un dépôt privé, même supprimé dans un commit suivant (il reste dans l'historique, les forks, les caches et les clones).

## Résolution

1. **Révoquer et remplacer le secret immédiatement** chez le fournisseur (c'est l'action prioritaire, avant tout nettoyage).
2. Vérifier les journaux d'utilisation du secret depuis la date de la fuite (accès suspects ?) ; si oui, traiter comme un incident (SEC-011).
3. Mettre à jour les applications et pipelines avec le nouveau secret (coffre, variables CI).
4. Nettoyer l'historique si nécessaire (dépôt public, conformité), en coordination avec l'équipe car cela réécrit l'historique :

```bash
git filter-repo --replace-text <(echo 'AKIAXXXXXXXXXXXXXXXX==>***SUPPRIMÉ***')
git push --force --all && git push --force --tags
```

   Demander ensuite à chacun de recloner ; contacter le support de la plateforme pour purger les caches des PR/MR si besoin.
5. Prévention : `.gitignore` des fichiers `.env`, crochet pre-commit (gitleaks), *secret scanning* et *push protection* activés sur la plateforme.

## Vérification

L'ancien secret est révoqué (test d'utilisation refusé), et les scanners ne détectent plus de secret dans le dépôt.

## Escalader si

Secret à fort impact (compte cloud administrateur, clé de signature) : alerter immédiatement le responsable sécurité.
