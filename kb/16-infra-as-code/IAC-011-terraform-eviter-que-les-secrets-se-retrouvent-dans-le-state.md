---
id: IAC-011
titre: "Terraform : éviter que les secrets se retrouvent dans le state"
categorie: "Infrastructure as Code > Terraform"
niveau: N3
faq: false
mots_cles: [Terraform, secrets, state, sensitive, backend chiffré, ephemeral, write-only, OpenTofu]
systemes: [Terraform 1.x, OpenTofu]
references: ["https://developer.hashicorp.com/terraform/language/state/sensitive-data", "https://opentofu.org/docs/language/state/encryption/"]
maj: 2026-12
---

## Symptômes

Un audit découvre des mots de passe de bases de données ou des clés en clair dans le fichier `terraform.tfstate`.

## Diagnostic

1. Le state contient la valeur de **tous** les attributs gérés, y compris les secrets ; `sensitive = true` masque seulement l'affichage dans la sortie, pas le stockage.
2. Où est stocké le state ? (fichier local, dépôt Git, backend distant) Qui peut le lire ?

## Résolution

1. **Jamais** de state dans Git ; utiliser un backend distant **chiffré** avec accès restreint (S3 avec chiffrement et politique stricte, Azure Storage, GCS, Terraform Cloud / HCP).
2. Ne pas générer ou faire transiter les secrets par Terraform quand c'est évitable : laisser le service générer et stocker le mot de passe dans un coffre (Key Vault, Secrets Manager, Vault), et y faire référence.
3. Sur les versions récentes de Terraform, utiliser les valeurs **éphémères** et les arguments **write-only** quand le fournisseur les prend en charge : la valeur n'est alors pas enregistrée dans le state.
4. OpenTofu propose le chiffrement natif du state.
5. Faire tourner les secrets qui ont été exposés dans un state accessible.

## Vérification

Une recherche dans le state ne trouve plus de secret en clair, et l'accès au backend est limité aux comptes de déploiement.

## Escalader si

State déjà exposé publiquement : procédure d'urgence (SEC-011).
