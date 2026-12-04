---
id: K8S-029
titre: "Kubernetes : déboguer un conteneur qui n'a pas de shell (kubectl debug)"
categorie: "Kubernetes > Pods"
niveau: N3
faq: false
mots_cles: [kubectl debug, conteneur éphémère, distroless, pas de shell, débogage, node debug]
systemes: [Kubernetes 1.25+]
references: ["https://kubernetes.io/docs/tasks/debug/debug-application/debug-running-pod/"]
maj: 2026-12
---

## Symptômes

`kubectl exec -it pod -- sh` échoue avec « executable file not found » : l'image est minimale (distroless) et ne contient ni shell ni outils.

## Diagnostic

Kubernetes permet d'ajouter un **conteneur éphémère** dans un pod en cours d'exécution, avec ses propres outils, qui partage le réseau (et éventuellement les processus) du conteneur cible.

## Résolution

1. Conteneur éphémère dans le pod, ciblant le conteneur `app` (pour voir ses processus) :

```bash
kubectl debug -it pod/api-7d9f -n app --image=busybox:1.36 --target=app
```

Depuis ce shell : `wget -qO- http://localhost:8080/health`, `nslookup db`, `ps`.

2. Copie du pod avec une autre image ou commande (le pod d'origine n'est pas touché) :

```bash
kubectl debug pod/api-7d9f -n app -it --copy-to=api-debug --container=app --image=busybox:1.36 -- sh
```

3. Déboguer un **nœud** (le système de fichiers du nœud est monté dans `/host`) :

```bash
kubectl debug node/worker-02 -it --image=ubuntu:24.04
```

4. Supprimer les pods de débogage créés par copie après usage.

## Vérification

Les tests réseau et applicatifs ont pu être réalisés depuis le conteneur de débogage.

## Escalader si

Les politiques de sécurité du cluster interdisent les conteneurs éphémères : demander une autorisation temporaire à l'équipe plateforme.
