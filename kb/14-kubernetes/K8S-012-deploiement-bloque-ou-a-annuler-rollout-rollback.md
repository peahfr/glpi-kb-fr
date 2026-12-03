---
id: K8S-012
titre: "Déploiement bloqué ou à annuler (rollout, rollback)"
categorie: "Kubernetes > Déploiements"
niveau: N3
faq: false
mots_cles: [rollout status, rollback, rollout undo, ProgressDeadlineExceeded, déploiement bloqué, maxUnavailable, revision]
systemes: [Kubernetes 1.28+]
references: ["kubectl rollout --help"]
maj: 2026-12
---

## Symptômes

`kubectl rollout status` ne se termine pas ; une nouvelle version déployée ne fonctionne pas et il faut revenir en arrière rapidement.

## Diagnostic

```bash
kubectl rollout status deploy/<nom> -n <ns> --timeout=120s
kubectl get rs -n <ns> -l app=<nom>                  # ancien et nouveau ReplicaSet
kubectl describe deploy/<nom> -n <ns> | grep -A5 Conditions   # ProgressDeadlineExceeded ?
kubectl rollout history deploy/<nom> -n <ns>
```

Les nouveaux pods sont souvent en `CrashLoopBackOff` (K8S-001), `ImagePullBackOff` (K8S-002) ou non prêts (K8S-014).

## Résolution

1. **Revenir à la version précédente** immédiatement :

```bash
kubectl rollout undo deploy/<nom> -n <ns>
kubectl rollout undo deploy/<nom> -n <ns> --to-revision=3     # révision précise
```

2. Corriger la nouvelle version, puis redéployer.
3. Avec GitOps (Argo CD, Flux) : revenir en arrière **dans Git** (sinon l'outil réapplique la version cassée).
4. Paramétrer une stratégie prudente : `maxUnavailable: 0`, `maxSurge: 1`, sondes de disponibilité correctes pour que les anciens pods restent en service tant que les nouveaux ne sont pas prêts.

## Vérification

`kubectl rollout status` indique `successfully rolled out` et l'application répond.

## Escalader si

Migration de base de données irréversible incluse dans la version : le retour en arrière applicatif peut ne pas suffire.
