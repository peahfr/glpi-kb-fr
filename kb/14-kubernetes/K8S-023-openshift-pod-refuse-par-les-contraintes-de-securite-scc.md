---
id: K8S-023
titre: "OpenShift : pod refusé par les contraintes de sécurité (SCC)"
categorie: "Kubernetes > OpenShift"
niveau: N3
faq: false
mots_cles: [OpenShift, SCC, restricted-v2, unable to validate against any security context constraint, runAsUser, UID arbitraire, anyuid, oc adm policy]
systemes: [Red Hat OpenShift 4.x]
references: ["oc describe pod", "oc adm policy who-can use scc"]
maj: 2026-12
---

## Symptômes

`pods "app-xxx" is forbidden: unable to validate against any security context constraint`, ou pod qui démarre puis échoue avec `Permission denied` (l'image suppose de tourner en root ou avec un UID précis).

## Diagnostic

1. `oc describe pod`/`oc get events` : quelle contrainte est violée (UID, capacités, volumes hostPath, privilèges) ?
2. Par défaut (`restricted-v2`), OpenShift lance les conteneurs avec un **UID arbitraire** du namespace et le **groupe root (GID 0)**, sans privilèges.
3. SCC appliquée à un pod existant : annotation `openshift.io/scc`.

## Résolution

1. **Adapter l'image** (meilleure solution) : ne pas exiger root, rendre les répertoires d'écriture accessibles au groupe 0 :

```dockerfile
RUN chgrp -R 0 /app/data && chmod -R g=u /app/data
USER 1001
```

2. Retirer du manifeste les `runAsUser` fixes incompatibles avec la plage du namespace (laisser OpenShift choisir).
3. Si un besoin particulier est justifié (ex. port < 1024, UID fixe imposé par un éditeur), accorder une SCC **à un compte de service dédié**, pas au compte `default` :

```bash
oc create sa app-legacy -n mon-projet
oc adm policy add-scc-to-user anyuid -z app-legacy -n mon-projet
```

   et référencer `serviceAccountName: app-legacy` dans le déploiement. Éviter `privileged`.

## Vérification

Le pod démarre ; `oc get pod -o yaml | grep scc` indique la SCC attendue (idéalement `restricted-v2`).

## Escalader si

Demande de SCC `privileged` ou `hostnetwork` : validation sécurité de la plateforme.
