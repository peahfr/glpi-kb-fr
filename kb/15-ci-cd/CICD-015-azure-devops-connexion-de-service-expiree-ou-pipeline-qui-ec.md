---
id: CICD-015
titre: "Azure DevOps : connexion de service expirée ou pipeline qui échoue à l'authentification"
categorie: "CI/CD > Azure DevOps"
niveau: N3
faq: false
mots_cles: [Azure DevOps, service connection, connexion de service, AADSTS7000222, secret expiré, fédération d'identité de charge de travail, agent pool, pipeline YAML]
systemes: [Azure DevOps Services, Azure Pipelines]
references: ["Project settings > Service connections"]
maj: 2026-12
---

## Symptômes

Une tâche Azure (AzureCLI, AzureRM, Terraform) échoue : `AADSTS7000222: The provided client secret keys are expired`, `Failed to obtain the Json Web Token`, ou « No hosted parallelism » / job en attente d'agent.

## Diagnostic

1. *Project settings > Service connections* > la connexion : type d'authentification (secret de principal de service ou **fédération d'identité de charge de travail**), date d'expiration du secret, historique d'utilisation.
2. Pipeline autorisé à utiliser la connexion (sécurité de la connexion, approbations et vérifications) ?
3. Agents : pool auto-hébergé en ligne (*Agent pools*), ou capacité parallèle hébergée disponible ?

## Résolution

1. **Convertir la connexion en fédération d'identité de charge de travail** (bouton *Convert* sur la connexion) : plus de secret à faire tourner (principe identique à CICD-014).
2. Sinon, renouveler le secret du principal de service dans Entra ID et mettre à jour la connexion.
3. Vérifier le rôle RBAC du principal sur l'étendue ciblée (AZ-003).
4. Agents auto-hébergés hors ligne : redémarrer le service de l'agent, vérifier proxy et version ; jobs en attente faute de parallélisme : demander/acheter la capacité ou utiliser des agents auto-hébergés.

## Vérification

Le pipeline s'authentifie et la tâche Azure réussit.

## Escalader si

Connexion partagée par de nombreux projets avec des droits larges : la découper par environnement.
