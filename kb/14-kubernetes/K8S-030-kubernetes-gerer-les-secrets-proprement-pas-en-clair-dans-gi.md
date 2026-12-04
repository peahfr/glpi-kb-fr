---
id: K8S-030
titre: "Kubernetes : gérer les secrets proprement (pas en clair dans Git)"
categorie: "Kubernetes > Sécurité"
niveau: N3
faq: false
mots_cles: [Secret Kubernetes, base64, External Secrets, Sealed Secrets, Vault, chiffrement etcd, GitOps]
systemes: [Kubernetes, External Secrets Operator, Sealed Secrets, HashiCorp Vault]
references: ["https://kubernetes.io/docs/concepts/configuration/secret/", "https://external-secrets.io"]
maj: 2026-12
---

## Symptômes

Des manifestes `Secret` sont versionnés dans Git ; un audit rappelle que leur contenu en base64 n'est **pas chiffré**.

## Diagnostic

1. Rechercher les secrets dans les dépôts (`kind: Secret`), et traiter comme compromis tout secret déjà poussé (CICD-010).
2. Vérifier si etcd chiffre les secrets au repos (configuration `EncryptionConfiguration` sur l'API server, ou option du service Kubernetes managé).

## Résolution

Choisir une approche compatible avec le GitOps :
1. **External Secrets Operator** : les secrets restent dans un coffre (Vault, Azure Key Vault, AWS Secrets Manager, GCP Secret Manager) ; Git ne contient qu'une référence (`ExternalSecret`).
2. **Sealed Secrets** : les secrets sont chiffrés avec la clé publique du cluster ; seul le contrôleur du cluster peut les déchiffrer (sauvegarder sa clé privée).
3. Activer le chiffrement au repos d'etcd et restreindre par RBAC la lecture des secrets (`get`, `list` sur `secrets`) aux seuls comptes nécessaires.
4. Faire tourner (renouveler) les secrets qui ont été exposés.

## Vérification

Plus aucun secret en clair dans Git (vérifié par un outil de détection en CI), et les applications lisent leurs secrets depuis la nouvelle source.

## Escalader si

Secret de production exposé publiquement : procédure d'urgence (SEC-011).
