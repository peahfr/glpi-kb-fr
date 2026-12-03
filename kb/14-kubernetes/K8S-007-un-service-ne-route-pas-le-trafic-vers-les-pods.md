---
id: K8S-007
titre: "Un Service ne route pas le trafic vers les pods"
categorie: "Kubernetes > Réseau"
niveau: N3
faq: false
mots_cles: [Service, endpoints, selector, targetPort, ClusterIP, connection refused service, EndpointSlice]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/"]
maj: 2026-12
---

## Symptômes

L'application est joignable directement sur l'IP du pod mais pas via le nom ou l'IP du Service.

## Diagnostic

```bash
kubectl get svc <svc> -n <ns> -o wide
kubectl get endpointslices -n <ns> -l kubernetes.io/service-name=<svc>   # vide = aucun pod sélectionné
kubectl get pods -n <ns> --show-labels
kubectl run test --rm -it --image=busybox -n <ns> -- wget -qO- http://<svc>:<port>
```

## Causes probables

- Le **sélecteur** du Service ne correspond pas aux étiquettes des pods (faute de frappe, étiquette changée).
- `targetPort` différent du port sur lequel écoute réellement le conteneur.
- Pods non prêts (*readiness* en échec) : ils sont exclus des endpoints (K8S-014).
- NetworkPolicy qui bloque (K8S-019).

## Résolution

1. Aligner `spec.selector` du Service avec `metadata.labels` du modèle de pod.
2. Corriger `targetPort` (ou utiliser le **nom** du port déclaré dans le conteneur).
3. Corriger la sonde de disponibilité.
4. Tester depuis un pod du même namespace, puis depuis un autre namespace (`<svc>.<ns>.svc.cluster.local`).

## Vérification

Les EndpointSlices listent les IP des pods et la requête de test répond.

## Escalader si

Endpoints corrects mais trafic perdu : kube-proxy / CNI à diagnostiquer.
