---
id: CICD-021
titre: "Git : annuler un commit déjà poussé (revert ou reset)"
categorie: "CI/CD > Git"
niveau: N2
faq: false
mots_cles: [git revert, git reset, annuler commit, force push, force-with-lease, historique]
systemes: [Git, GitHub, GitLab, Azure DevOps]
references: ["https://git-scm.com/docs/git-revert", "https://git-scm.com/docs/git-reset"]
maj: 2026-12
---

## Symptômes

Un commit erroné a été poussé (mauvais fichier, régression) et doit être annulé.

## Diagnostic

- Branche **partagée** (main, develop) : ne pas réécrire l'historique, d'autres personnes ont pu récupérer le commit.
- Commit **non encore poussé**, ou branche personnelle : la réécriture est possible.
- Le commit contient un **secret** : l'annulation ne suffit pas, voir CICD-010.

## Résolution

1. Branche partagée : créer un commit inverse.

```bash
git revert <sha>
git push
```

(Pour un commit de fusion : `git revert -m 1 <sha>`.)

2. Commit local non poussé : `git reset --soft HEAD~1` (garde les modifications) ou `git reset --hard HEAD~1` (les supprime).
3. Branche personnelle déjà poussée : après `reset`, pousser avec `git push --force-with-lease`, qui refuse d'écraser des commits ajoutés entre-temps par quelqu'un d'autre.
4. Erreur de manipulation : `git reflog` permet de retrouver un état précédent.

## Vérification

`git log` montre l'historique attendu et la CI repasse au vert.

## Escalader si

Branche protégée qui refuse le push forcé : c'est voulu, passer par un `revert`.
