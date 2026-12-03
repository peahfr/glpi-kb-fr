---
id: K8S-017
titre: "Namespace bloqué en état Terminating"
categorie: "Kubernetes > Objets"
niveau: N3
faq: false
mots_cles: [namespace Terminating, finalizers, suppression bloquée, APIService indisponible, ressource bloquée]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/"]
maj: 2026-12
---

## Symptômes

`kubectl delete namespace` ne se termine jamais ; le namespace reste en `Terminating`.

## Diagnostic

```bash
kubectl get namespace <ns> -o json | jq '.status.conditions'      # indique ce qui bloque
kubectl api-resources --verbs=list --namespaced -o name | \
  xargs -n1 kubectl get --show-kind --ignore-not-found -n <ns>     # ressources restantes
kubectl get apiservice | grep False                                 # API agrégée indisponible ?
```

## Causes probables

- Ressources restantes avec un **finalizer** dont le contrôleur a été supprimé avant (ex. opérateur désinstallé, cert-manager, contrôleur de stockage).
- APIService indisponible (metrics-server cassé) : le contrôleur ne peut pas lister toutes les ressources.

## Résolution

1. Corriger la cause : réinstaller temporairement le contrôleur pour qu'il nettoie, ou réparer l'APIService.
2. Retirer le finalizer **de la ressource bloquée** (en connaissance de cause : les ressources externes associées, comme un disque ou un enregistrement DNS, ne seront pas nettoyées) :

```bash
kubectl patch <type>/<nom> -n <ns> --type=merge -p '{"metadata":{"finalizers":[]}}'
```

3. Ne forcer le finalizer du **namespace** lui-même (via l'API `finalize`) qu'en dernier recours.

## Vérification

Le namespace disparaît de `kubectl get ns`.

## Escalader si

Ressources cloud orphelines possibles (équilibreurs, disques) : les vérifier et les supprimer côté fournisseur.
