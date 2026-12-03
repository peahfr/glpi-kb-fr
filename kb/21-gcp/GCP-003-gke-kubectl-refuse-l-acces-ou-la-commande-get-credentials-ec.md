---
id: GCP-003
titre: "GKE : kubectl refuse l'accès ou la commande get-credentials échoue"
categorie: "Google Cloud > GKE"
niveau: N3
faq: false
mots_cles: [GKE, get-credentials, gke-gcloud-auth-plugin, Unauthorized, cluster privé, réseaux autorisés, RBAC GKE]
systemes: [Google Kubernetes Engine]
references: ["gcloud container clusters get-credentials", "gke-gcloud-auth-plugin"]
maj: 2026-12
---

## Symptômes

`error: exec plugin: invalid apiVersion` / `gke-gcloud-auth-plugin not found`, `Unable to connect to the server: dial tcp … i/o timeout`, ou `Forbidden`.

## Diagnostic

1. Plugin d'authentification installé ? `gke-gcloud-auth-plugin --version` (obligatoire avec kubectl récent).
2. Accès réseau au plan de contrôle : cluster **privé**, **réseaux autorisés** du plan de contrôle (votre IP en fait-elle partie ?), point de terminaison DNS.
3. Droits : rôle IAM `roles/container.developer`/`clusterViewer` pour accéder au cluster, puis RBAC Kubernetes pour les actions (K8S-013).

## Résolution

```bash
gcloud components install gke-gcloud-auth-plugin        # ou paquet google-cloud-cli-gke-gcloud-auth-plugin
gcloud container clusters get-credentials gke-prod --region europe-west9 --project mon-projet
```

- Ajouter votre IP/plage aux réseaux autorisés, ou passer par le VPN/bastion, ou utiliser le point de terminaison DNS du plan de contrôle.
- Lier les droits Kubernetes à des **groupes Google** (Google Groups for RBAC) plutôt qu'à des utilisateurs individuels.

## Vérification

`kubectl get nodes` répond sur le bon cluster.

## Escalader si

Cluster sans aucun accès administrateur valide : rôle IAM `container.admin` par un administrateur du projet.
