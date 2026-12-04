---
id: AWS-019
titre: "AWS Backup : un job de sauvegarde échoue"
categorie: "Amazon Web Services > Sauvegarde AWS"
niveau: N2
faq: false
mots_cles: [AWS Backup, job échoué, rôle IAM, KMS, plan de sauvegarde, VSS, coffre de sauvegarde]
systemes: [AWS Backup, Amazon EC2, Amazon RDS, Amazon EFS]
references: ["https://docs.aws.amazon.com/aws-backup/latest/devguide/troubleshooting.html"]
maj: 2026-12
---

## Symptômes

Le tableau de bord AWS Backup affiche des jobs en *Failed* ou *Expired*, ou certaines ressources ne sont jamais sauvegardées.

## Diagnostic

1. *AWS Backup › Jobs* : message d'erreur du job.
2. **Sélection des ressources** du plan : par tags ou par ARN ; une ressource sans le bon tag n'est jamais incluse.
3. Rôle IAM utilisé par le plan (par défaut `AWSBackupDefaultServiceRole`) et ses droits.
4. Clé **KMS** des ressources chiffrées : le rôle de sauvegarde doit pouvoir l'utiliser.

## Causes probables

- Droits IAM ou KMS insuffisants (erreurs *Access Denied*).
- Fenêtre de sauvegarde trop courte (job *Expired* avant d'avoir démarré).
- Instance Windows avec option VSS activée mais prérequis absents.
- Ressource supprimée ou tag retiré.

## Résolution

1. Corriger la stratégie de la clé KMS ou les droits du rôle.
2. Allonger la fenêtre de démarrage et de fin du plan.
3. Corriger les tags de sélection.
4. Lancer une sauvegarde à la demande pour valider.

## Vérification

Le job suivant est *Completed* et un point de restauration apparaît dans le coffre ; une restauration de test réussit (VIRT-008).

## Escalader si

Exigence de protection contre la suppression : activer le verrouillage du coffre (*Vault Lock*) et une copie vers un autre compte.
