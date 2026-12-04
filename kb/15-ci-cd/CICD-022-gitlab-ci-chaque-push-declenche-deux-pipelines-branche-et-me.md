---
id: CICD-022
titre: "GitLab CI : chaque push déclenche deux pipelines (branche et merge request)"
categorie: "CI/CD > GitLab CI"
niveau: N2
faq: false
mots_cles: [GitLab CI, pipelines en double, merge request pipeline, workflow rules, CI_PIPELINE_SOURCE, CI_OPEN_MERGE_REQUESTS]
systemes: [GitLab]
references: ["https://docs.gitlab.com/ci/yaml/workflow/"]
maj: 2026-12
---

## Symptômes

Pour un même push sur une branche avec une merge request ouverte, deux pipelines tournent : un de branche et un de merge request (consommation de runners doublée).

## Diagnostic

Des règles `rules:` utilisant `$CI_PIPELINE_SOURCE == "merge_request_event"` dans certains jobs activent les pipelines de merge request, sans désactiver ceux de branche.

## Résolution

Ajouter en tête du `.gitlab-ci.yml` un bloc `workflow` qui choisit un seul type de pipeline :

```yaml
workflow:
  rules:
    - if: $CI_PIPELINE_SOURCE == "merge_request_event"
    - if: $CI_COMMIT_BRANCH && $CI_OPEN_MERGE_REQUESTS
      when: never
    - if: $CI_COMMIT_BRANCH
```

- merge request ouverte : seul le pipeline de merge request tourne ;
- branche sans merge request (ou branche par défaut) : pipeline de branche.

## Vérification

Un push sur une branche avec merge request ne crée plus qu'un seul pipeline.

## Escalader si

Des jobs de déploiement dépendent du type de pipeline : vérifier leurs propres `rules` après la modification.
