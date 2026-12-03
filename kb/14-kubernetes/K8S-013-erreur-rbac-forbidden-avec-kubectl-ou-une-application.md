---
id: K8S-013
titre: "Erreur RBAC « Forbidden » avec kubectl ou une application"
categorie: "Kubernetes > Sécurité"
niveau: N3
faq: false
mots_cles: [RBAC, Forbidden, cannot list resource, ServiceAccount, Role, RoleBinding, ClusterRole, kubectl auth can-i]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/reference/access-authn-authz/rbac/"]
maj: 2026-12
---

## Symptômes

`Error from server (Forbidden): pods is forbidden: User "jdupont" cannot list resource "pods" in API group "" in the namespace "prod"` (ou `system:serviceaccount:ns:sa` pour une application).

## Diagnostic

```bash
kubectl auth can-i list pods -n prod --as jdupont
kubectl auth can-i --list -n prod --as system:serviceaccount:monitoring:prometheus
kubectl get rolebindings,clusterrolebindings -A -o wide | grep -i jdupont
```

## Résolution

Accorder **le minimum nécessaire** dans le namespace concerné :

```yaml
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata: { name: lecture-pods, namespace: prod }
rules:
  - apiGroups: [""]
    resources: ["pods", "pods/log"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata: { name: lecture-pods-equipe, namespace: prod }
subjects:
  - kind: Group                 # groupe issu de l'OIDC / Entra ID
    name: equipe-app
    apiGroup: rbac.authorization.k8s.io
roleRef: { kind: Role, name: lecture-pods, apiGroup: rbac.authorization.k8s.io }
```

- Préférer des **groupes** (fournisseur d'identité) à des utilisateurs individuels.
- Réutiliser les rôles prédéfinis `view` / `edit` / `admin` via un RoleBinding namespacé.
- Éviter `cluster-admin` sauf pour l'équipe plateforme.

## Vérification

`kubectl auth can-i` répond `yes` pour l'action attendue et `no` pour le reste.

## Escalader si

Demande de droits à l'échelle du cluster : validation par l'équipe plateforme/sécurité.
