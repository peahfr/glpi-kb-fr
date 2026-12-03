---
id: IAC-008
titre: "Ansible Vault : chiffrer les secrets des playbooks"
categorie: "Infrastructure as Code > Ansible"
niveau: N3
faq: false
mots_cles: [ansible-vault, secrets Ansible, encrypt_string, vault password file, mot de passe en clair, vault-id]
systemes: [Ansible 2.15+ / ansible-core]
references: ["man ansible-vault"]
maj: 2026-12
---

## Symptômes

Des mots de passe ou clés API sont écrits en clair dans les inventaires ou variables du dépôt, ou l'exécution échoue avec `Attempting to decrypt but no vault secrets found`.

## Diagnostic

Repérer les secrets en clair (`grep -riE "password|token|secret" group_vars host_vars`) et vérifier comment le mot de passe Vault est fourni à l'exécution.

## Résolution

1. Chiffrer une valeur et la coller dans un fichier de variables :

```bash
ansible-vault encrypt_string 'MotDePasseBDD' --name 'db_password'
```

2. Ou chiffrer un fichier entier : `ansible-vault encrypt group_vars/prod/vault.yml` (convention : variables `vault_*` référencées depuis un fichier lisible).
3. Exécuter :

```bash
ansible-playbook site.yml --ask-vault-pass
ansible-playbook site.yml --vault-password-file ~/.ansible/vault_prod     # fichier hors dépôt, chmod 600
```

   En CI, fournir le mot de passe via un secret de la plateforme ; plusieurs coffres : `--vault-id prod@prompt`.
4. Ne jamais commiter le fichier de mot de passe Vault ; si un secret a été poussé en clair, appliquer CICD-010.
5. Alternative : récupérer les secrets à l'exécution depuis un coffre (HashiCorp Vault, Azure Key Vault, AWS Secrets Manager) via les plugins de lookup.

## Vérification

`grep` ne trouve plus de secret en clair et le playbook s'exécute avec le mot de passe Vault.

## Escalader si

Rotation nécessaire de nombreux secrets exposés : traiter comme un incident de sécurité.
