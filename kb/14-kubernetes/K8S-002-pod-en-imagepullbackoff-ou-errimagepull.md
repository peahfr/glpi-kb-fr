---
id: K8S-002
titre: "Pod en ImagePullBackOff ou ErrImagePull"
categorie: "Kubernetes > Pods"
niveau: N3
faq: false
mots_cles: [ImagePullBackOff, ErrImagePull, imagePullSecrets, registre privé, manifest unknown, unauthorized, pull access denied]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/"]
maj: 2026-12
---

## Symptômes

Le pod reste en `ImagePullBackOff` / `ErrImagePull`.

## Diagnostic

```bash
kubectl describe pod <pod> -n <ns> | sed -n '/Events/,$p'
```

| Message | Cause |
|---|---|
| `manifest unknown` / `not found` | nom ou **tag** d'image inexistant (faute de frappe, tag non poussé) |
| `unauthorized` / `pull access denied` | registre privé sans identifiants ou identifiants invalides |
| `toomanyrequests` | limite Docker Hub (DOCK-007) |
| `i/o timeout` / `x509` | réseau/proxy vers le registre, certificat non approuvé |

## Résolution

1. Vérifier que l'image existe : `docker manifest inspect registre/projet/image:tag` (ou via l'interface du registre).
2. Registre privé : créer le secret et le référencer :

```bash
kubectl create secret docker-registry regcred -n <ns> \
  --docker-server=registre.entreprise.local --docker-username=svc-k8s --docker-password='<jeton>'
```

```yaml
spec:
  imagePullSecrets:
    - name: regcred
```

   (ou l'attacher au ServiceAccount du namespace).
3. Registre interne avec AC privée : installer le certificat de l'AC sur les nœuds (configuration de containerd).
4. Proxy : configurer `HTTPS_PROXY` / `NO_PROXY` pour containerd sur les nœuds.
5. Cloud : rôle de pull sur le registre pour l'identité des nœuds (AKS + ACR : `az aks update --attach-acr` ; EKS + ECR : politique IAM des nœuds).

## Vérification

`kubectl get pod` passe en `ContainerCreating` puis `Running`.

## Escalader si

Le registre lui-même est indisponible : incident de plateforme.
