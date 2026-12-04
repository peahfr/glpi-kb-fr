---
id: GCP-009
titre: "Cloud Run : le service ne démarre pas ou renvoie 503"
categorie: "Google Cloud > Applications GCP"
niveau: N2
faq: false
mots_cles: [Cloud Run, 503, PORT, container failed to start, révision, Cloud Logging, démarrage]
systemes: [Google Cloud Run]
references: ["https://cloud.google.com/run/docs/troubleshooting"]
maj: 2026-12
---

## Symptômes

Le déploiement échoue avec « The user-provided container failed to start and listen on the port defined provided by the PORT=8080 environment variable », ou le service renvoie 503.

## Diagnostic

1. Journaux de la révision dans Cloud Logging (onglet *Journaux* du service).
2. Le conteneur doit écouter sur le port indiqué par la variable **`PORT`** (8080 par défaut), sur toutes les interfaces (`0.0.0.0`), pas seulement `127.0.0.1`.
3. Temps de démarrage, mémoire allouée, variables et secrets manquants.

## Résolution

1. Corriger l'application pour lire `PORT` et écouter sur `0.0.0.0`.
2. Augmenter la mémoire ou le CPU si les journaux montrent un dépassement.
3. Ajouter les variables et secrets nécessaires (Secret Manager).
4. Démarrage lent : activer le *CPU boost* au démarrage, ajuster la sonde de démarrage.
5. 503 intermittents sous charge : vérifier la concurrence et le nombre maximal d'instances.
6. Revenir à la révision précédente si besoin (répartition du trafic par révision).

## Vérification

La nouvelle révision reçoit 100 % du trafic et répond en 200.

## Escalader si

Erreurs côté dépendances (base, API externe) : voir GCP-006 et les journaux applicatifs.
