---
id: IAC-002
titre: "Terraform : le plan veut modifier ou recréer des ressources de façon inattendue (drift)"
categorie: "Infrastructure as Code > Terraform"
niveau: N3
faq: false
mots_cles: [drift, terraform plan, forces replacement, modification manuelle, ignore_changes, refresh-only, dérive]
systemes: [Terraform 1.x, OpenTofu]
references: ["terraform plan -refresh-only"]
maj: 2026-12
---

## Symptômes

`terraform plan` annonce des modifications que personne n'a faites dans le code, voire `# … must be replaced` sur une ressource critique (base de données, VM).

## Diagnostic

1. Lire attentivement le plan : quel attribut change, et pourquoi (`# forces replacement`) ?
2. Distinguer :
   - modification manuelle dans la console du cloud (**dérive**) ;
   - attribut modifié par le fournisseur lui-même (tags ajoutés par une politique, valeurs par défaut) ;
   - mise à jour de version du provider qui change un comportement ;
   - changement dans le code (variable, module mis à jour).
3. Voir uniquement la dérive sans rien modifier : `terraform plan -refresh-only`.

## Résolution

1. **Ne jamais appliquer un plan qui détruit une ressource critique sans comprendre pourquoi.**
2. Modification manuelle légitime : la reporter dans le code, puis replanifier (le plan doit devenir vide).
3. Modification manuelle non voulue : appliquer pour revenir à l'état décrit par le code.
4. Attribut géré ailleurs (tags de politique, nombre d'instances géré par un autoscaler) :

```hcl
lifecycle {
  ignore_changes  = [tags["CreatedBy"], desired_capacity]
  prevent_destroy = true        # protège les ressources critiques
}
```

5. Fixer les versions des providers (`required_providers` + fichier `.terraform.lock.hcl` commité).
6. Interdire les modifications manuelles en production (droits en lecture seule sur la console) et planifier une détection de dérive régulière.

## Vérification

`terraform plan` affiche « No changes ».

## Escalader si

Remplacement inévitable d'une ressource avec données : planifier migration et sauvegarde.
