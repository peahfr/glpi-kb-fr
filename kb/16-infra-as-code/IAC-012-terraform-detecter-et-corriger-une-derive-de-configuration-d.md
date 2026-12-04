---
id: IAC-012
titre: "Terraform : détecter et corriger une dérive de configuration (drift)"
categorie: "Infrastructure as Code > Terraform"
niveau: N2
faq: false
mots_cles: [Terraform, drift, dérive, refresh-only, detailed-exitcode, modification manuelle]
systemes: [Terraform 1.x, OpenTofu]
references: ["https://developer.hashicorp.com/terraform/tutorials/state/resource-drift"]
maj: 2026-12
---

## Symptômes

Des ressources ont été modifiées à la main dans la console cloud ; le prochain `terraform plan` propose des changements inattendus.

## Diagnostic

```bash
terraform plan -refresh-only
```

Affiche les écarts entre le state et la réalité, sans rien proposer de modifier dans l'infrastructure.

## Résolution

Pour chaque écart, décider :
1. **La modification manuelle est voulue** : la reporter dans le code Terraform, puis vérifier que `terraform plan` ne propose plus rien.
2. **La modification n'est pas voulue** : laisser Terraform remettre la configuration du code (`terraform apply`).
3. Accepter l'état réel dans le state seulement (sans changer le code) : `terraform apply -refresh-only`, puis aligner le code.

Pour l'avenir :
- planifier un `terraform plan -detailed-exitcode` quotidien en CI (code de sortie `2` = changements détectés) avec alerte ;
- restreindre les droits de modification dans la console aux cas d'urgence.

## Vérification

`terraform plan` affiche « No changes ».

## Escalader si

Dérive fréquente sur une ressource gérée aussi par un autre outil (script, autoscaling) : utiliser `lifecycle { ignore_changes = [...] }` sur l'attribut concerné, en le documentant.
