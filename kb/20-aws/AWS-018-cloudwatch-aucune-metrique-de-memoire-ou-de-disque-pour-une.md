---
id: AWS-018
titre: "CloudWatch : aucune métrique de mémoire ou de disque pour une instance EC2"
categorie: "Amazon Web Services > Supervision AWS"
niveau: N2
faq: false
mots_cles: [CloudWatch, agent CloudWatch, mémoire, disque, métriques EC2, CloudWatchAgentServerPolicy, SSM]
systemes: [Amazon EC2, Amazon CloudWatch, AWS Systems Manager]
references: ["https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/Install-CloudWatch-Agent.html"]
maj: 2026-12
---

## Symptômes

On veut une alerte sur la mémoire ou le disque d'une instance, mais ces métriques n'existent pas dans CloudWatch.

## Diagnostic

Par défaut, EC2 ne remonte que des métriques **vues de l'hyperviseur** (CPU, réseau, disque au niveau des volumes) ; la mémoire et l'espace des systèmes de fichiers nécessitent l'**agent CloudWatch** dans le système invité.

## Résolution

1. Rôle IAM de l'instance avec la politique gérée `CloudWatchAgentServerPolicy` (et `AmazonSSMManagedInstanceCore` pour Systems Manager, AWS-016).
2. Installer l'agent (paquet `amazon-cloudwatch-agent`, ou via Systems Manager *Run Command*).
3. Créer la configuration (assistant `amazon-cloudwatch-agent-config-wizard`), la stocker dans le *Parameter Store* pour la réutiliser sur toutes les instances, puis démarrer l'agent avec cette configuration.
4. Créer les alarmes sur les nouvelles métriques (espace CWAgent) : `mem_used_percent`, `disk_used_percent`.

## Vérification

Les métriques apparaissent dans l'espace de noms `CWAgent` après quelques minutes et l'alarme de test se déclenche.

## Escalader si

Parc important : déployer l'agent automatiquement (Systems Manager *State Manager* ou image standard, IAC-015).
