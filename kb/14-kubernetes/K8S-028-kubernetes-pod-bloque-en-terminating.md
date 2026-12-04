---
id: K8S-028
titre: "Kubernetes : pod bloqué en Terminating"
categorie: "Kubernetes > Pods"
niveau: N2
faq: false
mots_cles: [Terminating, pod bloqué, finalizer, force delete, grace-period, nœud injoignable]
systemes: [Kubernetes]
references: ["https://kubernetes.io/docs/tasks/run-application/force-delete-stateful-set-pod/"]
maj: 2026-12
---

## Symptômes

Un pod reste en état `Terminating` pendant des minutes ou des heures.

## Diagnostic

```bash
kubectl get pod <pod> -n app -o wide
kubectl get pod <pod> -n app -o jsonpath='{.metadata.finalizers}{"\n"}'
kubectl get node <nœud>
```

## Causes probables

- Le **nœud** hébergeant le pod est `NotReady` ou injoignable : le kubelet ne peut pas confirmer l'arrêt (K8S-006).
- Un **finalizer** attend une action d'un contrôleur (stockage, opérateur) qui ne se fait pas.
- Le processus du conteneur ignore le signal d'arrêt et le délai de grâce est long.
- Volume impossible à détacher.

## Résolution

1. Nœud en panne : rétablir le nœud si possible.
2. Suppression forcée (en connaissance de cause) :

```bash
kubectl delete pod <pod> -n app --grace-period=0 --force
```

Pour un pod de **StatefulSet**, n'utiliser la suppression forcée que si l'on est certain que le pod ne tourne plus réellement sur le nœud, sinon deux instances pourraient écrire sur les mêmes données.

3. Finalizer orphelin (contrôleur supprimé) : le retirer après avoir compris son rôle :

```bash
kubectl patch pod <pod> -n app -p '{"metadata":{"finalizers":null}}'
```

## Vérification

Le pod disparaît et le contrôleur en recrée un nouveau `Running`.

## Escalader si

Beaucoup de pods bloqués sur le même nœud : traiter le nœud (cordon, drain, remplacement).
