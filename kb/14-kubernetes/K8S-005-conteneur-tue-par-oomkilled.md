---
id: K8S-005
titre: "Conteneur tué par OOMKilled"
categorie: "Kubernetes > Ressources"
niveau: N3
faq: false
mots_cles: [OOMKilled, exit code 137, limits memory, requests, mémoire conteneur, JVM conteneur, kubectl top]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/"]
maj: 2026-12
---

## Symptômes

`kubectl describe pod` : `Last State: Terminated, Reason: OOMKilled, Exit Code: 137`.

## Diagnostic

```bash
kubectl describe pod <pod> -n <ns> | grep -A5 -E "Last State|Limits|Requests"
kubectl top pod <pod> -n <ns> --containers
```

Le conteneur a dépassé sa limite `resources.limits.memory` : le noyau le tue. (Si le **nœud** manque de mémoire, des pods sont évincés : K8S-011.)

## Résolution

1. Mesurer la consommation réelle en charge (supervision Prometheus : `container_memory_working_set_bytes`).
2. Ajuster la limite avec une marge, et fixer `requests` proche de l'usage habituel :

```yaml
resources:
  requests: { memory: "512Mi", cpu: "250m" }
  limits:   { memory: "1Gi" }
```

3. Applications Java/.NET/Node : les configurer selon la limite du conteneur (`-XX:MaxRAMPercentage=75` pour Java ; `--max-old-space-size` pour Node).
4. Fuite mémoire (consommation qui croît jusqu'au plantage) : remonter aux développeurs.

## Vérification

Plus de redémarrage `OOMKilled` sur plusieurs jours.

## Escalader si

Besoin mémoire supérieur à la taille des nœuds : revoir le dimensionnement des nœuds.
