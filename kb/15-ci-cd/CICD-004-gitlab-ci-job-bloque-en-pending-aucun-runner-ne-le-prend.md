---
id: CICD-004
titre: "GitLab CI : job bloqué en « pending », aucun runner ne le prend"
categorie: "CI/CD > GitLab CI"
niveau: N3
faq: false
mots_cles: [GitLab CI, pending, stuck, no runners, tags runner, gitlab-runner, run untagged, protected runner]
systemes: [GitLab CE/EE, GitLab Runner]
references: ["gitlab-runner verify", "gitlab-runner list"]
maj: 2026-12
---

## Symptômes

« This job is stuck because you don't have any active runners online or available with any of these tags assigned to them ».

## Diagnostic

1. **Tags** du job (`tags:`) : un runner doit posséder **tous** ces tags.
2. Runner configuré pour **ne pas** prendre les jobs sans tag (option *Run untagged jobs*) ?
3. Runner **protégé** : il ne prend que les jobs des branches/tags protégés.
4. Sur la machine du runner :

```bash
gitlab-runner status
gitlab-runner verify
gitlab-runner list
journalctl -u gitlab-runner -n 50
```

## Résolution

1. Aligner les tags du job et ceux du runner (Paramètres > CI/CD > Runners > modifier le runner).
2. Activer *Run untagged jobs* si c'est la convention, ou ajouter des tags aux jobs.
3. Redémarrer le service : `gitlab-runner restart` ; enregistrer à nouveau un runner supprimé côté GitLab (jeton d'authentification `glrt-…`).
4. Augmenter `concurrent` dans `/etc/gitlab-runner/config.toml` si les jobs attendent parce que le runner est occupé.

## Vérification

Le job passe en `running` sur le runner attendu.

## Escalader si

Runners partagés de l'instance indisponibles : équipe qui administre GitLab.
