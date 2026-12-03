---
id: K8S-021
titre: "Release Helm bloquée (« another operation is in progress »)"
categorie: "Kubernetes > Helm"
niveau: N3
faq: false
mots_cles: [Helm, pending-upgrade, pending-install, another operation is in progress, helm rollback, helm history, release failed]
systemes: [Helm 3, Kubernetes 1.28+]
references: ["helm history", "helm rollback"]
maj: 2026-12
---

## Symptômes

`Error: UPGRADE FAILED: another operation (install/upgrade/rollback) is in progress` ; la release reste en `pending-upgrade` ou `pending-install` après une interruption (pipeline annulé, timeout).

## Diagnostic

```bash
helm list -n <ns> -a
helm history <release> -n <ns>
```

## Résolution

1. Revenir à la dernière révision déployée avec succès :

```bash
helm rollback <release> <revision_ok> -n <ns>
```

2. Si c'était la toute première installation (aucune révision valide) : `helm uninstall <release> -n <ns>` puis réinstaller.
3. En dernier recours, supprimer le secret de la révision bloquée (Helm stocke l'état dans des secrets `sh.helm.release.v1.<release>.v<N>`) :

```bash
kubectl get secrets -n <ns> -l owner=helm,name=<release>
kubectl delete secret sh.helm.release.v1.<release>.v<N> -n <ns>
```

4. Dans les pipelines : `helm upgrade --install --atomic --timeout 10m` (annulation automatique en cas d'échec) et ne pas tuer un job Helm en cours.

## Vérification

`helm list` affiche la release en `deployed` et une nouvelle mise à jour fonctionne.

## Escalader si

Échec de mise à jour dû à des ressources modifiées hors de Helm (conflits de propriété) : réaligner les manifestes avec l'équipe applicative.
