---
id: AZ-012
titre: "AKS : mettre à niveau un cluster (version Kubernetes plus prise en charge)"
categorie: "Microsoft Azure > AKS"
niveau: N3
faq: false
mots_cles: [AKS, mise à niveau AKS, version non prise en charge, az aks upgrade, node pool, surge, PDB, canal de mise à niveau automatique]
systemes: [Azure Kubernetes Service]
references: ["az aks get-upgrades", "az aks upgrade"]
maj: 2026-12
---

## Symptômes

Avertissement « version Kubernetes hors support » ; un cluster qui n'est plus pris en charge ne reçoit plus de correctifs.

## Diagnostic

```bash
az aks show -g rg-aks -n aks-prod --query "{version:kubernetesVersion, pools:agentPoolProfiles[].{nom:name, version:orchestratorVersion}}"
az aks get-upgrades -g rg-aks -n aks-prod -o table
```

Avant toute mise à niveau : API Kubernetes **dépréciées** utilisées par vos manifestes (outils comme `kubent` / pluto), PodDisruptionBudgets trop stricts (K8S-020), quota de vCPU pour les nœuds supplémentaires (AZ-002).

## Résolution

1. Mettre à niveau **version mineure par version mineure** (1.30 → 1.31 → 1.32), d'abord sur un cluster hors production.
2. Plan de contrôle puis pools de nœuds :

```bash
az aks upgrade -g rg-aks -n aks-prod --kubernetes-version 1.32.x --control-plane-only
az aks nodepool upgrade -g rg-aks --cluster-name aks-prod -n userpool --kubernetes-version 1.32.x --max-surge 33%
```

3. `--max-surge` ajoute des nœuds temporaires pour drainer sans perte de capacité.
4. Mettre en place un **canal de mise à niveau automatique** (`patch` ou `stable`) et une **fenêtre de maintenance** planifiée, ainsi que la mise à jour automatique de l'image des nœuds.

## Vérification

`kubectl get nodes` affiche la nouvelle version sur tous les nœuds, et les applications sont saines.

## Escalader si

Échec de drainage en boucle (PDB) ou opération bloquée : examiner l'état de l'opération (`az aks show --query provisioningState`) et ouvrir un ticket Azure si nécessaire.
