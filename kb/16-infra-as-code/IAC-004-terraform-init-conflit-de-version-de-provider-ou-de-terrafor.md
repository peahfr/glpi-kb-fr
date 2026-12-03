---
id: IAC-004
titre: "Terraform init : conflit de version de provider ou de Terraform"
categorie: "Infrastructure as Code > Terraform"
niveau: N3
faq: false
mots_cles: [terraform init, provider version, Failed to query available provider packages, lock file, required_version, terraform init -upgrade]
systemes: [Terraform 1.x, OpenTofu]
references: ["terraform init -upgrade", "terraform providers lock"]
maj: 2026-12
---

## Symptômes

- `Error: Failed to query available provider packages … no available releases match the given constraints`
- `Error: Unsupported Terraform Core version`
- `the cached package … does not match any of the checksums recorded in the dependency lock file`

## Diagnostic

```bash
terraform version
terraform providers           # contraintes de version par module
cat .terraform.lock.hcl
```

## Causes probables

- Contraintes incompatibles entre le code racine et un module.
- Version de Terraform du poste différente de celle de la CI.
- Fichier de verrouillage généré sur une autre plateforme (Windows/macOS) sans les sommes de contrôle Linux de la CI.

## Résolution

1. Aligner les contraintes (`~> 4.0` plutôt qu'une version exacte dans les modules) et mettre à niveau volontairement : `terraform init -upgrade`.
2. Fixer la version de Terraform partout (`required_version`, image de CI, outil `tfenv`/`mise`).
3. Générer les sommes de contrôle pour toutes les plateformes utilisées, puis commiter :

```bash
terraform providers lock -platform=linux_amd64 -platform=darwin_arm64 -platform=windows_amd64
```

4. Environnement sans Internet : miroir de providers (`provider_installation` dans `.terraformrc`).

## Vérification

`terraform init` puis `terraform plan` fonctionnent à l'identique sur les postes et en CI.

## Escalader si

Mise à niveau majeure d'un provider (changements incompatibles) : la traiter comme un projet, avec lecture du guide de migration.
