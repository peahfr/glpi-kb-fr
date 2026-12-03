---
id: K8S-001
titre: "Pod en CrashLoopBackOff"
categorie: "Kubernetes > Pods"
niveau: N3
faq: false
mots_cles: [CrashLoopBackOff, kubectl logs --previous, restart count, exit code, pod redémarre, Back-off restarting failed container]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/"]
maj: 2026-12
---

## Symptômes

`kubectl get pods` affiche `CrashLoopBackOff` avec un compteur `RESTARTS` qui augmente.

## Diagnostic

```bash
kubectl describe pod <pod> -n <ns>             # Last State, Exit Code, Reason, Events
kubectl logs <pod> -n <ns> --previous          # journaux du conteneur AVANT le dernier plantage
kubectl logs <pod> -n <ns> -c <conteneur>      # pods multi-conteneurs
kubectl get events -n <ns> --sort-by=.lastTimestamp | tail -20
```

`Exit Code` : 1 = erreur applicative ; 137 = tué (OOMKilled, K8S-005, ou sonde de vivacité) ; 127 = commande introuvable ; 0 = le processus se termine normalement (mauvaise commande pour un service).

## Causes probables

- Configuration absente ou erronée (ConfigMap/Secret, variable d'environnement, K8S-018).
- Dépendance indisponible au démarrage (base de données, service externe).
- **Sonde de vivacité** (*liveness*) trop agressive qui tue un conteneur lent à démarrer (K8S-014).
- Limite mémoire trop basse.

## Résolution

1. Corriger la cause indiquée par `logs --previous` et `describe`.
2. Sonde trop stricte : ajouter une `startupProbe` ou augmenter `initialDelaySeconds` / `failureThreshold`.
3. Déboguer un conteneur qui plante trop vite : `kubectl debug <pod> -it --copy-to=debug-pod --container=<c> -- sh` (copie du pod avec un shell), ou remplacer temporairement la commande par `sleep infinity`.
4. Une fois corrigé : `kubectl rollout restart deployment/<nom> -n <ns>`.

## Vérification

Pod en `Running`, `READY 1/1`, compteur de redémarrages stable.

## Escalader si

Plantage lié au code applicatif : transmettre les journaux et la version de l'image aux développeurs.
