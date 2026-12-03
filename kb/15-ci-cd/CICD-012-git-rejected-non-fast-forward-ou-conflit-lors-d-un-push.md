---
id: CICD-012
titre: "Git : « rejected (non-fast-forward) » ou conflit lors d'un push"
categorie: "CI/CD > Git"
niveau: N2
faq: false
mots_cles: [non-fast-forward, rejected, git pull --rebase, conflit git, merge conflict, force push, protected branch]
systemes: [Git]
references: ["git pull --rebase", "git push --force-with-lease"]
maj: 2026-12
---

## Symptômes

```
! [rejected]        main -> main (non-fast-forward)
error: failed to push some refs
hint: Updates were rejected because the tip of your current branch is behind
```

## Diagnostic

Quelqu'un a poussé des commits sur la même branche depuis votre dernière récupération. `git status` et `git log --oneline --graph --all -15` montrent la divergence.

## Résolution

1. Intégrer les changements distants, puis pousser :

```bash
git pull --rebase origin main
# en cas de conflit : éditer les fichiers, puis
git add <fichiers>
git rebase --continue
git push
```

2. Abandonner un rebase mal engagé : `git rebase --abort`.
3. Sur **votre** branche de travail uniquement, après un rebase volontaire : `git push --force-with-lease` (refuse d'écraser des commits que vous n'avez pas vus). **Jamais** de force push sur `main` ou une branche partagée.
4. Bonne pratique : branches courtes, mises à jour fréquentes avec la branche principale, fusion par merge request/pull request.

## Vérification

Le push réussit et `git log origin/main` contient vos commits.

## Escalader si

Historique de la branche principale réécrit par erreur : restaurer depuis le reflog d'un clone à jour ou le journal de la plateforme, avant que d'autres ne poussent par-dessus.
