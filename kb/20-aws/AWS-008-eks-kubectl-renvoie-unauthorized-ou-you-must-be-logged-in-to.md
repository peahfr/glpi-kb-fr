---
id: AWS-008
titre: "EKS : kubectl renvoie « Unauthorized » ou « You must be logged in to the server »"
categorie: "Amazon Web Services > EKS"
niveau: N3
faq: false
mots_cles: [EKS, Unauthorized, You must be logged in, access entries, aws-auth, aws eks update-kubeconfig, IAM role, cluster creator]
systemes: [Amazon EKS]
references: ["aws eks update-kubeconfig", "aws eks list-access-entries"]
maj: 2026-12
---

## Symptômes

`error: You must be logged in to the server (Unauthorized)` avec kubectl sur un cluster EKS.

## Diagnostic

1. Identité AWS utilisée : `aws sts get-caller-identity` (profil, rôle assumé ?).
2. kubeconfig à jour pour ce cluster et ce rôle : `aws eks update-kubeconfig --name eks-prod --region eu-west-3 [--role-arn …]`.
3. L'identité IAM a-t-elle accès au **cluster Kubernetes** ? Deux mécanismes :
   - **Access entries** (recommandé) : `aws eks list-access-entries --cluster-name eks-prod` ;
   - ancien ConfigMap **aws-auth** dans `kube-system`.

Être administrateur AWS ne donne pas automatiquement accès à Kubernetes.

## Résolution

1. Créer une entrée d'accès et lui associer une politique :

```bash
aws eks create-access-entry --cluster-name eks-prod --principal-arn arn:aws:iam::123456789012:role/EquipePlateforme
aws eks associate-access-policy --cluster-name eks-prod \
  --principal-arn arn:aws:iam::123456789012:role/EquipePlateforme \
  --policy-arn arn:aws:eks::aws:cluster-access-policy/AmazonEKSClusterAdminPolicy --access-scope type=cluster
```

   (Pour des droits limités : `AmazonEKSViewPolicy`, portée `namespace`, ou RBAC Kubernetes avec des groupes : K8S-013.)
2. Utiliser des **rôles** partagés par équipe plutôt que des utilisateurs IAM.
3. Migrer les entrées `aws-auth` vers les access entries (mode d'authentification `API`).

## Vérification

`kubectl get nodes` répond ; `kubectl auth can-i --list` montre les droits attendus.

## Escalader si

Plus aucune identité n'a accès au cluster : utiliser le rôle créateur du cluster ou le support AWS.
