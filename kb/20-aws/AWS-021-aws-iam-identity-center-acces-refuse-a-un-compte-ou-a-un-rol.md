---
id: AWS-021
titre: "AWS IAM Identity Center : accès refusé à un compte ou à un rôle"
categorie: "Amazon Web Services > Identités AWS"
niveau: N2
faq: false
mots_cles: [IAM Identity Center, SSO, permission set, aws sso login, accès refusé, multi-comptes]
systemes: [AWS IAM Identity Center, AWS Organizations, AWS CLI v2]
references: ["https://docs.aws.amazon.com/singlesignon/latest/userguide/troubleshooting.html"]
maj: 2026-12
---

## Symptômes

L'utilisateur ne voit pas un compte AWS dans son portail d'accès, ou obtient « AccessDenied » une fois connecté ; en ligne de commande, `aws sso login` échoue.

## Diagnostic

1. Console IAM Identity Center › *Comptes AWS* : l'utilisateur (ou son groupe) est-il **affecté** au compte avec un **ensemble d'autorisations** (*permission set*) ?
2. Le contenu de l'ensemble d'autorisations permet-il l'action demandée ? (AWS-002)
3. Groupe synchronisé depuis Entra ID (SCIM) : l'appartenance est-elle à jour ?
4. CLI : profil configuré (`aws configure sso`), session expirée.

## Résolution

1. Affecter le groupe au compte avec l'ensemble d'autorisations adapté (moindre privilège).
2. Modifier l'ensemble d'autorisations, puis le **reprovisionner** sur les comptes concernés.
3. CLI : `aws sso login --profile <profil>` puis `aws sts get-caller-identity --profile <profil>`.
4. Vérifier la durée de session de l'ensemble d'autorisations si les déconnexions sont trop fréquentes.

## Vérification

Le compte apparaît dans le portail et l'action autorisée fonctionne.

## Escalader si

Une SCP (stratégie de contrôle des services) de l'organisation bloque l'action : décision de l'équipe qui gère AWS Organizations.
