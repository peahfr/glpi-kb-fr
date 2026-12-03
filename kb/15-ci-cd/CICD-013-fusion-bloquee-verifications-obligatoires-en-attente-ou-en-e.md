---
id: CICD-013
titre: "Fusion bloquée : vérifications obligatoires en attente ou en échec"
categorie: "CI/CD > Git"
niveau: N3
faq: false
mots_cles: [branch protection, required status checks, Expected — Waiting for status to be reported, merge bloqué, rulesets, approbations]
systemes: [GitHub, GitLab]
references: ["Documentation GitHub : rulesets / branch protection"]
maj: 2026-12
---

## Symptômes

La pull request indique « Expected — Waiting for status to be reported » ou « Required statuses must pass before merging » alors que le pipeline semble terminé.

## Diagnostic

1. Le **nom** de la vérification exigée dans la règle de protection correspond-il exactement au nom du job actuel ? (Un job renommé ou une matrice modifiée crée une nouvelle vérification ; l'ancienne reste attendue indéfiniment.)
2. Le workflow ne s'est-il pas exécuté à cause d'un filtre `paths` (une vérification obligatoire qui ne démarre jamais bloque la fusion) ?
3. Approbations exigées, branche pas à jour avec la base, conversations non résolues, commits non signés ?

## Résolution

1. Mettre à jour la liste des vérifications obligatoires (règles de protection / *rulesets*) avec les noms actuels des jobs.
2. Workflows filtrés par chemin : prévoir un job « résumé » toujours exécuté qui sert de vérification obligatoire unique.
3. Mettre à jour la branche (bouton *Update branch* / rebase).
4. Obtenir les approbations requises (CODEOWNERS).
5. Ne pas contourner la protection par un administrateur sauf procédure d'urgence documentée.

## Vérification

Toutes les vérifications sont vertes et le bouton de fusion est actif.

## Escalader si

Règles de protection incohérentes au niveau de l'organisation : revue par les administrateurs de la plateforme.
