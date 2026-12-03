---
id: IAC-010
titre: "AWX / Ansible Automation Platform : un job échoue"
categorie: "Infrastructure as Code > Ansible"
niveau: N3
faq: false
mots_cles: [AWX, Ansible Automation Platform, job template, execution environment, credentials, inventaire dynamique, project sync, collection manquante]
systemes: [AWX, Red Hat Ansible Automation Platform]
references: ["Sortie du job (mode verbeux)"]
maj: 2026-12
---

## Symptômes

Un *job template* échoue alors que le playbook fonctionne en ligne de commande ; ou la synchronisation du projet échoue.

## Diagnostic

1. Relancer le job en **verbosité 3 (Debug)** et lire la première erreur.
2. Erreurs typiques :
   - `couldn't resolve module/action 'community.general.xxx'` → **collection absente** de l'environnement d'exécution ;
   - `UNREACHABLE` / authentification → **credential** machine incorrect ou non associé au template (IAC-005) ;
   - hôte absent → **inventaire** non synchronisé ou mauvaise source ;
   - échec de *project sync* → identifiant Git (SCM credential), branche, accès réseau au dépôt.
3. AWX exécute les playbooks dans un **environnement d'exécution** (image de conteneur), pas sur votre poste : versions de Python/Ansible/collections différentes.

## Résolution

1. Déclarer les collections dans `collections/requirements.yml` du projet (installées à la synchronisation) ou construire un environnement d'exécution personnalisé avec `ansible-builder`.
2. Associer le bon credential (machine, coffre, cloud) au template ; secrets stockés dans AWX, jamais dans le dépôt.
3. Resynchroniser l'inventaire (source dynamique : Azure, AWS, VMware…) et le projet.
4. Accès Git : credential SCM avec clé de déploiement en lecture.

## Vérification

Le job se termine en *Successful* avec la même sortie qu'en ligne de commande.

## Escalader si

Problème de capacité (jobs en attente, nœuds d'exécution saturés) : administration de la plateforme.
