---
id: AWS-009
titre: "EKS : les nœuds ne rejoignent pas le cluster"
categorie: "Amazon Web Services > EKS"
niveau: N3
faq: false
mots_cles: [EKS, nœuds NotReady, node group, NodeCreationFailure, rôle IAM nœud, CNI, VPC CNI, plus d'adresses IP, sous-réseau]
systemes: [Amazon EKS]
references: ["aws eks describe-nodegroup", "AWSSupport-TroubleshootEKSWorkerNode (SSM)"]
maj: 2026-12
---

## Symptômes

Groupe de nœuds en `CREATE_FAILED` (`NodeCreationFailure: Instances failed to join the kubernetes cluster`), ou nœuds `NotReady`.

## Diagnostic

```bash
aws eks describe-nodegroup --cluster-name eks-prod --nodegroup-name ng-app --query "nodegroup.health"
kubectl get nodes ; kubectl describe node <noeud>
kubectl get pods -n kube-system -l k8s-app=aws-node
```

Automatisation SSM **AWSSupport-TroubleshootEKSWorkerNode** : vérifie rôle, réseau, points de terminaison.

## Causes probables

- **Rôle IAM des nœuds** sans les politiques requises (AmazonEKSWorkerNodePolicy, AmazonEC2ContainerRegistryReadOnly, politique CNI) ou sans entrée d'accès.
- Sous-réseaux privés sans accès à l'API EKS, à ECR et à STS (pas de NAT ni de points de terminaison VPC).
- **Épuisement des adresses IP** du sous-réseau : le VPC CNI attribue une IP du VPC à chaque pod.
- Groupe de sécurité qui bloque nœuds ↔ plan de contrôle.
- AMI ou version de kubelet incompatible avec la version du cluster.

## Résolution

1. Corriger les politiques du rôle des nœuds / l'entrée d'accès de type `EC2_LINUX`.
2. Ajouter NAT ou points de terminaison VPC (ecr.api, ecr.dkr, s3, sts, ec2, logs).
3. Manque d'IP : sous-réseaux plus grands, CIDR secondaire, *prefix delegation* du VPC CNI.
4. Utiliser l'AMI EKS optimisée correspondant à la version du cluster ; mettre à jour les modules complémentaires (vpc-cni, kube-proxy, coredns).

## Vérification

Nœuds `Ready` et pods système `Running`.

## Escalader si

Échec persistant après vérifications : support AWS avec les résultats de l'automatisation SSM.
