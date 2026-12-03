---
id: CICD-017
titre: "Argo CD : application OutOfSync ou Degraded"
categorie: "CI/CD > GitOps"
niveau: N3
faq: false
mots_cles: [Argo CD, OutOfSync, Degraded, Progressing, sync failed, ignoreDifferences, self-heal, prune, GitOps]
systemes: [Argo CD 2.x/3.x, Kubernetes]
references: ["argocd app get", "argocd app diff"]
maj: 2026-12
---

## Symptômes

L'application reste **OutOfSync** après une synchronisation, ou passe en **Degraded** / reste en **Progressing**.

## Diagnostic

```bash
argocd app get mon-app                # état de chaque ressource et message d'erreur
argocd app diff mon-app               # différences entre Git et le cluster
kubectl get events -n <ns> --sort-by=.lastTimestamp | tail
```

- **OutOfSync persistant** : un champ est modifié en permanence par un autre acteur (HPA qui change `replicas`, contrôleur qui ajoute des annotations, valeurs par défaut injectées par un webhook).
- **Sync failed** : manifeste invalide, CRD absente, droits insuffisants du compte Argo CD, hook en échec.
- **Degraded / Progressing** : les ressources ne deviennent pas saines (pods en CrashLoopBackOff, Ingress sans adresse, PVC Pending) — voir les fiches K8S.

## Résolution

1. Ignorer les champs gérés ailleurs :

```yaml
spec:
  ignoreDifferences:
    - group: apps
      kind: Deployment
      jsonPointers: [/spec/replicas]
```

2. Corriger le manifeste dans **Git** (jamais à la main dans le cluster si `selfHeal` est actif : Argo CD l'annulerait).
3. CRD avant les ressources qui l'utilisent : vagues de synchronisation (`argocd.argoproj.io/sync-wave`) ou option `SkipDryRunOnMissingResource=true`.
4. Diagnostiquer les ressources non saines avec les fiches Kubernetes (K8S-001, K8S-004, K8S-008).
5. Retour arrière : `git revert` du commit fautif (K8S-012).

## Vérification

Application **Synced** et **Healthy**.

## Escalader si

Problème d'accès au dépôt Git ou au cluster cible (identifiants, certificats) : configuration d'Argo CD par l'équipe plateforme.
