---
id: CICD-005
titre: "GitLab CI : variable protégée ou masquée absente dans le job"
categorie: "CI/CD > GitLab CI"
niveau: N3
faq: false
mots_cles: [variables GitLab, variable protégée, branche protégée, masked variable, environment scope, variable vide]
systemes: [GitLab CE/EE]
references: ["Documentation GitLab : CI/CD variables"]
maj: 2026-12
---

## Symptômes

Une variable CI/CD définie dans les paramètres du projet est vide dans le job, ou le job échoue à l'authentification.

## Diagnostic

1. La variable est-elle **protégée** ? Elle n'est alors disponible que pour les pipelines des branches et tags **protégés**.
2. Son **environnement** (*environment scope*) correspond-il à l'`environment:` du job ?
3. Est-elle définie au niveau groupe/projet attendu, et non écrasée par une variable du même nom dans `.gitlab-ci.yml` ?
4. Variable « masquée » refusée à l'enregistrement : la valeur ne respecte pas les contraintes (longueur minimale, caractères).

## Résolution

1. Protéger la branche (Paramètres > Dépôt > Branches protégées) ou utiliser une variable non protégée pour les environnements de test.
2. Faire correspondre l'*environment scope* (ex. `production`, `review/*`).
3. Pour les fichiers (kubeconfig, clé) : variable de type **Fichier**, utilisée via son chemin (`$KUBECONFIG`).
4. Secrets sensibles : intégration avec un coffre (HashiCorp Vault, fournisseur cloud) via jeton OIDC (`id_tokens`) plutôt que variables statiques.

## Vérification

Ajouter une étape de contrôle qui teste la présence sans l'afficher : `test -n "$MA_VARIABLE" && echo présente`.

## Escalader si

Besoin d'utiliser un secret de production sur des branches non protégées : à refuser (risque d'exfiltration via une MR).
