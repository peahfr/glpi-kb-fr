---
id: AWS-011
titre: "Lambda : expiration du délai (timeout) ou erreur de permission"
categorie: "Amazon Web Services > Lambda"
niveau: N3
faq: false
mots_cles: [Lambda, Task timed out, AccessDeniedException, rôle d'exécution, VPC Lambda, NAT, CloudWatch Logs, mémoire Lambda]
systemes: [AWS Lambda]
references: ["CloudWatch Logs /aws/lambda/<fonction>"]
maj: 2026-12
---

## Symptômes

`Task timed out after 3.00 seconds`, `AccessDeniedException`, ou absence totale de journaux.

## Diagnostic

1. Journaux : groupe CloudWatch `/aws/lambda/<fonction>` (ligne `REPORT` : durée, mémoire utilisée/maximale).
2. Pas de journaux du tout : le **rôle d'exécution** n'a pas les droits `logs:CreateLogStream`/`PutLogEvents` (politique *AWSLambdaBasicExecutionRole*).
3. Fonction **attachée à un VPC** : elle n'a plus d'accès Internet ni aux services AWS publics sans **NAT Gateway** ou points de terminaison VPC → appels qui expirent.

## Résolution

1. Timeout : augmenter le délai (max 15 min) **et** la mémoire (le CPU alloué est proportionnel à la mémoire) ; si l'appel externe est bloqué, corriger le réseau plutôt que le délai.
2. VPC : sous-réseaux privés avec route vers une NAT Gateway, ou points de terminaison VPC pour les services appelés (S3, DynamoDB, Secrets Manager…).
3. Permissions : ajouter au rôle d'exécution les actions nécessaires (AWS-002) ; pour les déclencheurs (API Gateway, S3), la **politique de ressource** de la fonction doit autoriser le service appelant.
4. Démarrages à froid gênants : *provisioned concurrency* ou réduction des dépendances.

## Vérification

Invocations réussies, durée nettement inférieure au délai, journaux présents.

## Escalader si

Limite de concurrence du compte atteinte (`TooManyRequestsException`) : quota à augmenter (AWS-006).
