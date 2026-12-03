---
id: K8S-008
titre: "Ingress : erreurs 404 ou 502/503"
categorie: "Kubernetes > Réseau"
niveau: N3
faq: false
mots_cles: [Ingress, ingress-nginx, 404 default backend, 502, 503, ingressClassName, TLS secret, host rule]
systemes: [Kubernetes 1.28+, ingress-nginx, Traefik]
references: ["https://kubernetes.io/docs/concepts/services-networking/ingress/"]
maj: 2026-12
---

## Symptômes

L'URL publique renvoie `404 Not Found` (page du contrôleur par défaut), `502 Bad Gateway` ou `503 Service Temporarily Unavailable`.

## Diagnostic

```bash
kubectl get ingress -A
kubectl describe ingress <ing> -n <ns>                  # règles, backend, événements
kubectl logs -n ingress-nginx deploy/ingress-nginx-controller --tail=100
```

| Erreur | Cause probable |
|---|---|
| 404 | `host` ou `path` qui ne correspondent pas, `ingressClassName` absent ou erroné (Ingress ignoré par le contrôleur) |
| 503 | le Service backend n'a aucun endpoint prêt (K8S-007) |
| 502 | le backend refuse/coupe la connexion : mauvais port, backend en HTTPS alors que l'Ingress parle HTTP |

## Résolution

1. Vérifier `spec.ingressClassName` (ex. `nginx`) et le `host` exact (avec le DNS qui pointe vers l'IP du contrôleur).
2. `pathType: Prefix` pour les chemins avec sous-pages.
3. Backend HTTPS : annotation `nginx.ingress.kubernetes.io/backend-protocol: "HTTPS"`.
4. TLS : le secret référencé dans `spec.tls` doit exister **dans le même namespace** que l'Ingress (cert-manager : vérifier `kubectl get certificate -n <ns>`).
5. Gros envois : `nginx.ingress.kubernetes.io/proxy-body-size: "64m"` (équivalent WEB-004).

## Vérification

`curl -v https://app.entreprise.fr` renvoie la page de l'application.

## Escalader si

Le contrôleur Ingress lui-même ne reçoit pas le trafic : équilibreur de charge ou DNS en amont.
