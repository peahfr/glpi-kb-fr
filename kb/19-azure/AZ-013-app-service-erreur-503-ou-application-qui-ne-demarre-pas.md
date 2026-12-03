---
id: AZ-013
titre: "App Service : erreur 503 ou application qui ne démarre pas"
categorie: "Microsoft Azure > App Service"
niveau: N2
faq: false
mots_cles: [App Service, 503, Application Error, conteneur ne démarre pas, Log stream, Kudu, WEBSITES_PORT, Diagnose and solve problems]
systemes: [Azure App Service (Linux, Windows, conteneurs)]
references: ["az webapp log tail", "Diagnostiquer et résoudre les problèmes"]
maj: 2026-12
---

## Symptômes

« :( Application Error », `503 Service Unavailable`, ou le site met très longtemps puis échoue après un déploiement.

## Diagnostic

1. **Diagnostiquer et résoudre les problèmes** (portail) : détecteurs « Disponibilité et performances », « Échecs de démarrage de conteneur ».
2. Journaux en direct :

```bash
az webapp log config -g rg-app -n app-web --docker-container-logging filesystem
az webapp log tail -g rg-app -n app-web
```

3. Console **Kudu** (`https://app-web.scm.azurewebsites.net`) : fichiers déployés, variables d'environnement.

## Causes probables

- Conteneur qui écoute sur un port non attendu : définir `WEBSITES_PORT` (ou le port par défaut 80/8080 selon la pile).
- Commande de démarrage incorrecte, dépendance manquante dans le paquet déployé.
- Paramètre d'application ou référence Key Vault non résolue (AZ-009).
- Démarrage trop long (délai `WEBSITES_CONTAINER_START_TIME_LIMIT`), plan saturé (CPU/mémoire), quota atteint.

## Résolution

1. Corriger le port, la commande de démarrage ou la configuration indiqués par les journaux.
2. Revenir à la version précédente : **emplacements de déploiement** (swap inverse) ou redéploiement de l'artefact précédent.
3. Augmenter le niveau/nombre d'instances si le plan est saturé.
4. Activer le **contrôle d'intégrité** (*Health check*) pour retirer automatiquement les instances défaillantes.

## Vérification

Le site répond `200` et les journaux montrent un démarrage normal.

## Escalader si

Problème de plateforme (plusieurs applications du plan touchées) : *Resource Health* et support Azure.
