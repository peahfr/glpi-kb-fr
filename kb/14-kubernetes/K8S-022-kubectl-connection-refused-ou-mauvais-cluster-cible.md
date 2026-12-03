---
id: K8S-022
titre: "kubectl : « connection refused » ou mauvais cluster ciblé"
categorie: "Kubernetes > Outils"
niveau: N3
faq: false
mots_cles: [kubectl, kubeconfig, context, connection refused, localhost:8080, KUBECONFIG, kubelogin, mauvais cluster]
systemes: [kubectl, AKS, EKS, kubeadm]
references: ["kubectl config --help"]
maj: 2026-12
---

## Symptômes

`The connection to the server localhost:8080 was refused`, `Unable to connect to the server: dial tcp … i/o timeout`, ou — plus dangereux — une commande exécutée sur le mauvais cluster.

## Diagnostic

```bash
kubectl config current-context
kubectl config get-contexts
echo $KUBECONFIG
kubectl cluster-info
```

`localhost:8080` = aucun kubeconfig chargé.

## Résolution

1. Charger le bon fichier : `export KUBECONFIG=~/.kube/config-prod` (ou fusionner plusieurs fichiers : `KUBECONFIG=~/.kube/a:~/.kube/b`).
2. Récupérer les identifiants d'un cluster managé :

```bash
az aks get-credentials -g rg-aks -n aks-prod          # AKS (kubelogin pour Entra ID)
aws eks update-kubeconfig --name eks-prod --region eu-west-3   # EKS
```

3. Changer de contexte : `kubectl config use-context aks-prod`.
4. Timeout : accès réseau à l'API (cluster privé : passer par le VPN/bastion, IP autorisées sur l'API publique).
5. **Prévenir les erreurs de cluster** : afficher le contexte dans l'invite du shell (kube-ps1), noms de contextes explicites (`PROD-…`), droits en lecture seule par défaut sur la production.

## Vérification

`kubectl get nodes` répond depuis le bon cluster.

## Escalader si

Jeton expiré ou accès refusé par l'authentification du fournisseur : vérifier les droits (K8S-013, AZ, AWS).
