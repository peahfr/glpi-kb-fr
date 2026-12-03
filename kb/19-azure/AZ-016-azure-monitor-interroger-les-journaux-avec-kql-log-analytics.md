---
id: AZ-016
titre: "Azure Monitor : interroger les journaux avec KQL (Log Analytics)"
categorie: "Microsoft Azure > Supervision"
niveau: N2
faq: false
mots_cles: [KQL, Log Analytics, Azure Monitor, requête journaux, AzureActivity, SigninLogs, Heartbeat, alerte de journal]
systemes: [Azure Monitor, Log Analytics, Microsoft Sentinel]
references: ["Documentation Kusto Query Language (KQL)"]
maj: 2026-12
---

## Symptômes

Besoin de retrouver une information dans les journaux Azure : qui a supprimé une ressource, quelles VM ne remontent plus, quelles connexions ont échoué.

## Diagnostic

Ouvrir l'espace de travail **Log Analytics** > **Journaux**. Les tables dépendent de ce qui est collecté (paramètres de diagnostic, agent Azure Monitor, Entra ID).

## Résolution

Requêtes utiles :

```kusto
// Qui a supprimé ou modifié des ressources (7 derniers jours)
AzureActivity
| where TimeGenerated > ago(7d) and OperationNameValue endswith "DELETE"
| project TimeGenerated, Caller, ResourceGroup, _ResourceId, ActivityStatusValue
| order by TimeGenerated desc

// VM qui ne remontent plus (agent arrêté ou VM éteinte)
Heartbeat
| summarize DernierSignal = max(TimeGenerated) by Computer
| where DernierSignal < ago(15m)

// Échecs de connexion Entra par utilisateur (si les journaux Entra sont envoyés)
SigninLogs
| where TimeGenerated > ago(1d) and ResultType != "0"
| summarize Echecs = count() by UserPrincipalName, ResultType, ResultDescription
| order by Echecs desc
```

Transformer une requête en **alerte de recherche de journal** (bouton *Nouvelle règle d'alerte*), avec un groupe d'actions (e-mail, Teams, webhook vers GLPI pour créer un ticket).

## Vérification

La requête renvoie les données attendues et l'alerte se déclenche sur un cas de test.

## Escalader si

Tables absentes : configurer les paramètres de diagnostic des ressources concernées (attention aux coûts d'ingestion, AZ-005).
