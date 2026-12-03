---
id: IAC-003
titre: "Terraform : prendre en charge une ressource existante (import)"
categorie: "Infrastructure as Code > Terraform"
niveau: N3
faq: false
mots_cles: [terraform import, bloc import, ressource existante, already exists, generate-config-out, migration vers IaC]
systemes: [Terraform 1.5+, OpenTofu]
references: ["terraform plan -generate-config-out"]
maj: 2026-12
---

## Symptômes

`Error: A resource with the ID "…" already exists - to be managed via Terraform this resource needs to be imported`, ou besoin de passer sous Terraform une infrastructure créée à la main.

## Diagnostic

Identifier l'**ID** attendu par le provider pour ce type de ressource (documentation du provider, section *Import*) : ID de ressource Azure complet, ARN ou ID AWS, nom…

## Résolution

Méthode déclarative (Terraform ≥ 1.5) :

```hcl
import {
  to = azurerm_resource_group.app
  id = "/subscriptions/<sub>/resourceGroups/rg-app-prod"
}
```

```bash
terraform plan -generate-config-out=genere.tf    # génère une configuration de départ
# relire, nettoyer et intégrer genere.tf dans le code, puis :
terraform plan                                   # doit annoncer l'import, sans modification
terraform apply
```

Ancienne méthode : `terraform import azurerm_resource_group.app /subscriptions/…`.

- Relire la configuration générée : elle contient souvent des valeurs par défaut inutiles ou des attributs calculés à retirer.
- Le bloc `import` peut être supprimé après l'application.

## Vérification

`terraform state list` contient la ressource et `terraform plan` est vide.

## Escalader si

Grand nombre de ressources à importer : utiliser des outils d'aide à l'import (ex. aztfexport pour Azure) et procéder par lots.
