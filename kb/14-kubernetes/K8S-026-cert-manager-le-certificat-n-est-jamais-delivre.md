---
id: K8S-026
titre: "cert-manager : le certificat n'est jamais délivré"
categorie: "Kubernetes > Ingress et certificats"
niveau: N2
faq: false
mots_cles: [cert-manager, Certificate, Let's Encrypt, ACME, HTTP-01, DNS-01, challenge, Issuer]
systemes: [Kubernetes, cert-manager]
references: ["https://cert-manager.io/docs/troubleshooting/"]
maj: 2026-12
---

## Symptômes

La ressource `Certificate` reste à `READY False`, le site affiche le certificat par défaut du contrôleur Ingress.

## Diagnostic

Suivre la chaîne des ressources créées par cert-manager :

```bash
kubectl describe certificate app-tls -n app
kubectl get certificaterequest,order,challenge -n app
kubectl describe challenge -n app
kubectl logs -n cert-manager deploy/cert-manager
```

## Causes probables

- **HTTP-01** : l'URL `http://<domaine>/.well-known/acme-challenge/...` n'est pas joignable depuis Internet (DNS qui ne pointe pas vers l'Ingress, port 80 fermé, redirection forcée mal gérée, mauvaise `ingressClassName`).
- **DNS-01** : identifiants du fournisseur DNS invalides ou droits insuffisants.
- `Issuer` / `ClusterIssuer` non prêt (compte ACME non enregistré).
- Limites de délivrance de Let's Encrypt atteintes après de nombreux essais.

## Résolution

1. Vérifier que le nom de domaine pointe vers l'adresse publique de l'Ingress et que le port 80 est ouvert.
2. Corriger la classe d'Ingress utilisée par le solveur dans l'Issuer.
3. Corriger le secret d'identifiants DNS.
4. Tester d'abord avec l'environnement de **staging** de Let's Encrypt pour éviter les limites.
5. Supprimer la `CertificateRequest` en échec pour relancer.

## Vérification

`kubectl get certificate -n app` affiche `READY True` et le navigateur présente le bon certificat.

## Escalader si

Domaine interne non joignable depuis Internet : utiliser DNS-01 ou une autorité interne (Issuer de type CA).
