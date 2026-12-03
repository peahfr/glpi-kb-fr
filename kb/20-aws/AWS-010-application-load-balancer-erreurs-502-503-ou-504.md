---
id: AWS-010
titre: "Application Load Balancer : erreurs 502, 503 ou 504"
categorie: "Amazon Web Services > Équilibrage de charge"
niveau: N2
faq: false
mots_cles: [ALB, 502 Bad Gateway, 503, 504, target group, health check, cibles unhealthy, idle timeout, groupe de sécurité]
systemes: [Elastic Load Balancing (ALB)]
references: ["aws elbv2 describe-target-health", "Journaux d'accès ALB"]
maj: 2026-12
---

## Symptômes

L'ALB renvoie `502`, `503` ou `504` au lieu de la page de l'application.

## Diagnostic

```bash
aws elbv2 describe-target-health --target-group-arn <arn> \
  --query "TargetHealthDescriptions[].{cible:Target.Id,port:Target.Port,etat:TargetHealth.State,raison:TargetHealth.Reason}"
```

| Erreur | Cause probable |
|---|---|
| 503 | aucune cible saine dans le groupe (toutes *unhealthy*) ou aucune cible enregistrée |
| 502 | la cible a fermé la connexion ou répondu de façon invalide (application qui plante, keep-alive plus court que le délai d'inactivité de l'ALB, mauvais protocole HTTP/HTTPS) |
| 504 | la cible ne répond pas dans le délai (*idle timeout* 60 s par défaut) |

## Résolution

1. **Health check** : chemin existant qui renvoie 200 (ex. `/healthz`), port et protocole corrects, codes acceptés adaptés.
2. Le **groupe de sécurité des cibles** doit autoriser le trafic venant du groupe de sécurité de l'ALB sur le port de l'application.
3. 502 : keep-alive du serveur applicatif **supérieur** au délai d'inactivité de l'ALB ; vérifier les journaux de l'application.
4. 504 : traiter la lenteur (WEB-005) ou augmenter le délai d'inactivité si le traitement est légitimement long.
5. Activer les **journaux d'accès** de l'ALB (S3) pour l'analyse (`target_status_code`, `request_processing_time`).

## Vérification

Cibles *healthy* et réponses 200 via l'ALB.

## Escalader si

Pics de charge saturant les cibles : Auto Scaling à revoir.
