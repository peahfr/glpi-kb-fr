---
id: K8S-018
titre: "Modification de ConfigMap ou de Secret non prise en compte par les pods"
categorie: "Kubernetes > Configuration"
niveau: N3
faq: false
mots_cles: [ConfigMap, Secret, variables d'environnement, rollout restart, subPath, reloader, configuration non appliquée]
systemes: [Kubernetes 1.28+]
references: ["https://kubernetes.io/docs/concepts/configuration/configmap/"]
maj: 2026-12
---

## Symptômes

Une valeur a été modifiée dans un ConfigMap ou un Secret mais l'application utilise toujours l'ancienne.

## Diagnostic

Comment la configuration est-elle consommée ?
- **Variables d'environnement** (`env`, `envFrom`) : lues au démarrage du conteneur, **jamais** mises à jour à chaud.
- **Volume monté** : le fichier est mis à jour après un délai (jusqu'à une minute environ), sauf avec `subPath` (jamais mis à jour). L'application doit en plus relire le fichier.

```bash
kubectl exec <pod> -n <ns> -- env | grep MA_VARIABLE
kubectl exec <pod> -n <ns> -- cat /etc/config/app.yaml
```

## Résolution

1. Redémarrer les pods de façon progressive :

```bash
kubectl rollout restart deployment/<nom> -n <ns>
```

2. Automatiser : ajouter une annotation contenant l'empreinte de la configuration dans le modèle de pod (Helm : `checksum/config: {{ include (print $.Template.BasePath "/configmap.yaml") . | sha256sum }}`), ou utiliser un contrôleur de type *Reloader*.
3. ConfigMaps immuables versionnés (`app-config-v2`) : chaque changement crée un nouveau déploiement traçable.

## Vérification

`kubectl exec … env` ou la lecture du fichier montrent la nouvelle valeur et l'application se comporte en conséquence.

## Escalader si

Secrets gérés par un coffre externe (External Secrets, CSI Secrets Store) : vérifier la synchronisation de l'opérateur.
