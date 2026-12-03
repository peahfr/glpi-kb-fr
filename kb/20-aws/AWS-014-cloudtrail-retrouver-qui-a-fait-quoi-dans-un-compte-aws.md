---
id: AWS-014
titre: "CloudTrail : retrouver qui a fait quoi dans un compte AWS"
categorie: "Amazon Web Services > Sécurité et audit"
niveau: N2
faq: false
mots_cles: [CloudTrail, qui a supprimé, audit AWS, lookup-events, Event history, CloudTrail Lake, Athena, investigation]
systemes: [AWS CloudTrail]
references: ["aws cloudtrail lookup-events"]
maj: 2026-12
---

## Symptômes

Une ressource a été supprimée ou modifiée et il faut savoir par qui, quand et depuis où ; ou investigation de sécurité.

## Diagnostic

**Historique des événements** (90 derniers jours, événements de gestion, **par région**) :

```bash
aws cloudtrail lookup-events --region eu-west-3 \
  --lookup-attributes AttributeKey=EventName,AttributeValue=TerminateInstances \
  --start-time 2026-12-01 --query "Events[].{date:EventTime,qui:Username,evt:EventName}" --output table

aws cloudtrail lookup-events --lookup-attributes AttributeKey=ResourceName,AttributeValue=i-0abc123
```

Le détail JSON (`CloudTrailEvent`) donne l'identité complète (`userIdentity`, rôle assumé, session SSO), l'adresse IP source et l'agent utilisateur.

Les événements IAM, STS et CloudFront globaux sont enregistrés dans **us-east-1**.

## Résolution

1. Au-delà de 90 jours ou pour des requêtes complexes : un **trail** multi-région vers S3 (idéalement un trail d'**organisation** vers un compte de journalisation dédié, avec verrouillage des objets), interrogé avec **Athena** ou **CloudTrail Lake**.
2. Activer les **événements de données** (S3, Lambda) pour les ressources sensibles (coût à maîtriser).
3. Alertes sur les actions critiques (connexion root, désactivation de CloudTrail, modification d'IAM) via EventBridge ou GuardDuty.

## Vérification

L'auteur, l'heure et la source de l'action sont identifiés et consignés dans le ticket.

## Escalader si

Action réalisée par une identité inconnue ou depuis une IP suspecte : incident de sécurité (SEC-011).
