---
id: IAC-001
titre: "Terraform : « Error acquiring the state lock »"
categorie: "Infrastructure as Code > Terraform"
niveau: N3
faq: false
mots_cles: [Terraform, state lock, Error acquiring the state lock, force-unlock, backend, DynamoDB, blob lease, OpenTofu]
systemes: [Terraform 1.x, OpenTofu]
references: ["terraform force-unlock"]
maj: 2026-12
---

## Symptômes

```
Error: Error acquiring the state lock
Lock Info:
  ID:        3f2a…
  Who:       runner@ci-42
  Operation: OperationTypeApply
```

## Diagnostic

1. Une autre exécution (collègue, pipeline) est-elle **réellement** en cours ? Vérifier les pipelines et demander à la personne indiquée dans `Who`.
2. Le verrou peut être orphelin après un pipeline annulé ou un poste qui a perdu la connexion.

## Résolution

1. Si une exécution tourne : attendre sa fin.
2. Si le verrou est orphelin (confirmé) :

```bash
terraform force-unlock 3f2a…            # l'ID affiché dans le message
```

3. Ne jamais lancer deux `apply` en parallèle sur le même état ; centraliser les `apply` dans la CI avec un mécanisme de file (`concurrency` GitHub, `resource_group` GitLab).
4. Backends avec verrouillage : S3 (verrouillage natif par fichier dans les versions récentes, ou table DynamoDB), Azure Blob (bail), GitLab/Terraform Cloud.

## Vérification

`terraform plan` s'exécute sans erreur de verrou.

## Escalader si

Un `apply` a été interrompu en plein milieu : faire un `plan` immédiatement pour vérifier la cohérence entre l'état et l'infrastructure réelle.
