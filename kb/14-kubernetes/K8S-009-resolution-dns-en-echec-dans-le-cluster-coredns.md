---
id: K8S-009
titre: "Résolution DNS en échec dans le cluster (CoreDNS)"
categorie: "Kubernetes > Réseau"
niveau: N3
faq: false
mots_cles: [CoreDNS, DNS Kubernetes, could not resolve host pod, ndots, kube-dns, resolv.conf pod, svc.cluster.local]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/administer-cluster/dns-debugging-resolution/"]
maj: 2026-12
---

## Symptômes

Les pods n'arrivent pas à résoudre les noms des Services ou des domaines externes ; erreurs intermittentes de résolution.

## Diagnostic

```bash
kubectl run dnstest --rm -it --image=busybox:1.36 -- nslookup kubernetes.default
kubectl run dnstest --rm -it --image=busybox:1.36 -- nslookup www.debian.org
kubectl get pods -n kube-system -l k8s-app=kube-dns
kubectl logs -n kube-system -l k8s-app=kube-dns --tail=50
kubectl get configmap coredns -n kube-system -o yaml
```

## Causes probables

- Pods CoreDNS en erreur ou surchargés.
- Redirection vers des DNS amont injoignables (`forward . /etc/resolv.conf` des nœuds).
- NetworkPolicy qui bloque le port 53 vers kube-system.
- Lenteur due à `ndots:5` (chaque nom externe est d'abord essayé avec tous les suffixes internes).

## Résolution

1. Redémarrer/augmenter CoreDNS : `kubectl -n kube-system rollout restart deploy/coredns`, plus de réplicas ou NodeLocal DNSCache.
2. Corriger les DNS amont dans le ConfigMap CoreDNS (`forward . 10.0.0.10 10.0.0.11`) ou sur les nœuds.
3. Autoriser UDP/TCP 53 vers CoreDNS dans les NetworkPolicies (K8S-019).
4. Applications qui résolvent beaucoup de noms externes : utiliser des FQDN terminés par un point, ou réduire `ndots` via `dnsConfig` du pod.

## Vérification

Les deux `nslookup` de test répondent immédiatement.

## Escalader si

Cluster managé : vérifier les composants gérés par le fournisseur.
