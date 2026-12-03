---
id: AWS-002
titre: "AWS : « AccessDenied » / « is not authorized to perform »"
categorie: "Amazon Web Services > IAM"
niveau: N2
faq: false
mots_cles: [AccessDenied, IAM, is not authorized to perform, politique IAM, SCP, permissions boundary, policy simulator, explicit deny]
systemes: [AWS IAM, AWS Organizations]
references: ["aws sts get-caller-identity", "IAM Policy Simulator", "aws iam simulate-principal-policy"]
maj: 2026-12
---

## Symptômes

`User: arn:aws:iam::123456789012:user/jdupont is not authorized to perform: ec2:RunInstances on resource: … because no identity-based policy allows the ec2:RunInstances action` (ou `with an explicit deny in a service control policy`).

## Diagnostic

1. **Qui suis-je vraiment ?** `aws sts get-caller-identity` (mauvais profil, rôle non assumé : erreur fréquente).
2. Lire la fin du message : il indique **quel type de politique** bloque (aucune politique d'identité ne l'autorise, refus explicite, SCP, permissions boundary, politique de ressource, politique de session).
3. Tester : **IAM Policy Simulator** ou `aws iam simulate-principal-policy --policy-source-arn <arn> --action-names ec2:RunInstances`.
4. Rechercher l'événement dans **CloudTrail** (AWS-014) : `errorCode = AccessDenied` donne l'action et la ressource exactes.

## Logique d'évaluation

Refus explicite (n'importe quelle politique) > SCP de l'organisation > politique de ressource > permissions boundary > politique de session > politique d'identité. Il faut une autorisation **et** aucun refus à chaque niveau applicable.

## Résolution

1. Ajouter l'action manquante à la politique (au plus juste, sur les ressources précises, éventuellement avec conditions).
2. Refus par SCP/boundary : à traiter avec l'équipe qui gère l'organisation (c'est souvent volontaire : région interdite, service non autorisé).
3. KMS : la **politique de clé** doit aussi autoriser le principal (accès à S3/EBS chiffrés).
4. Utiliser des rôles (SSO / IAM Identity Center) plutôt que des utilisateurs IAM avec clés d'accès.

## Vérification

L'action réussit ; le simulateur renvoie *allowed*.

## Escalader si

Demande de `AdministratorAccess` : validation sécurité, préférer un rôle limité ou un accès temporaire.
