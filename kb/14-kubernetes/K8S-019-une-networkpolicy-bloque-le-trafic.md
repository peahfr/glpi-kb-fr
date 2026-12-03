---
id: K8S-019
titre: "Une NetworkPolicy bloque le trafic"
categorie: "Kubernetes > Réseau"
niveau: N3
faq: false
mots_cles: [NetworkPolicy, trafic bloqué, default deny, egress, ingress, podSelector, namespaceSelector, DNS bloqué]
systemes: [Kubernetes 1.28+, Calico, Cilium]
references: ["https://kubernetes.io/docs/concepts/services-networking/network-policies/"]
maj: 2026-12
---

## Symptômes

Après l'ajout de politiques réseau, des pods ne communiquent plus (timeouts), y compris pour la résolution DNS.

## Diagnostic

```bash
kubectl get networkpolicy -n <ns>
kubectl describe networkpolicy <np> -n <ns>
kubectl get pods -n <ns> --show-labels
```

Règles clés : dès qu'une politique sélectionne un pod pour un sens (Ingress ou Egress), **tout ce qui n'est pas explicitement autorisé dans ce sens est refusé**. Les politiques s'additionnent (union des autorisations).

Outils : `cilium monitor` / Hubble (Cilium), journaux de flux de Calico.

## Résolution

1. Une politique de refus par défaut en sortie bloque aussi le **DNS** : l'autoriser explicitement :

```yaml
egress:
  - to:
      - namespaceSelector: { matchLabels: { kubernetes.io/metadata.name: kube-system } }
        podSelector: { matchLabels: { k8s-app: kube-dns } }
    ports:
      - { protocol: UDP, port: 53 }
      - { protocol: TCP, port: 53 }
```

2. Autoriser le flux applicatif précis (étiquettes source/destination, port).
3. Attention aux sélecteurs : `namespaceSelector` et `podSelector` dans **le même élément** = ET ; dans deux éléments distincts = OU.
4. Accès depuis le contrôleur Ingress : autoriser son namespace.

## Vérification

Test de connexion entre les pods concernés réussi ; les flux non autorisés restent bloqués.

## Escalader si

Le plugin réseau ne prend pas en charge les NetworkPolicies (elles sont alors ignorées) : à valider avec l'équipe plateforme.
