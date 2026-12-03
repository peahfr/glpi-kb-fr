---
id: DOCK-007
titre: "Docker Hub : « toomanyrequests: You have reached your pull rate limit »"
categorie: "Conteneurs (Docker / Podman) > Registres"
niveau: N3
faq: false
mots_cles: [pull rate limit, toomanyrequests, Docker Hub, miroir de registre, registry mirror, Harbor, authentification Docker Hub]
systemes: [Docker Engine, Kubernetes, CI/CD]
references: ["registry-mirrors (daemon.json)"]
maj: 2026-12
---

## Symptômes

Les pulls d'images échouent en CI ou sur les nœuds Kubernetes : `toomanyrequests: You have reached your pull rate limit`.

## Diagnostic

Docker Hub limite le nombre de pulls pour les accès **anonymes** (par adresse IP) et pour les comptes gratuits. Derrière une IP publique partagée (NAT de l'entreprise, runners CI), la limite est vite atteinte.

## Résolution

1. **S'authentifier** (compte de service avec abonnement adapté) sur les machines qui tirent les images :

```bash
docker login -u svc-ci           # jeton d'accès plutôt que mot de passe
```

   Kubernetes : secret `imagePullSecrets` de type `kubernetes.io/dockerconfigjson`.
2. Mettre en place un **cache/miroir** interne (Harbor, Nexus, GitLab Dependency Proxy, registre en mode pull-through) et le déclarer :

```json
{ "registry-mirrors": ["https://miroir.entreprise.local"] }
```

3. Copier les images de base critiques dans votre propre registre et y référencer les images par **digest** (`image@sha256:…`) pour la reproductibilité.
4. Utiliser des registres publics alternatifs quand l'éditeur y publie ses images (ex. `public.ecr.aws`, `ghcr.io`, `quay.io`).

## Vérification

Les pipelines et les nœuds tirent les images sans erreur.

## Escalader si

Dépendance forte à des images publiques non maîtrisées : politique de registre interne à définir (sécurité de la chaîne d'approvisionnement).
