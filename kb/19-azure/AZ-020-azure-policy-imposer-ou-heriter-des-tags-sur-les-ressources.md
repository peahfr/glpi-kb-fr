---
id: AZ-020
titre: "Azure Policy : imposer ou hériter des tags sur les ressources"
categorie: "Microsoft Azure > Gouvernance"
niveau: N2
faq: false
mots_cles: [Azure Policy, tags, étiquettes, héritage de tag, Modify, remédiation, gouvernance, FinOps]
systemes: [Azure Policy]
references: ["https://learn.microsoft.com/azure/azure-resource-manager/management/tag-policies"]
maj: 2026-12
---

## Symptômes

Les ressources n'ont pas de tags cohérents (centre de coût, environnement, propriétaire) : impossible de répartir la facture ou de savoir à qui appartient une ressource.

## Diagnostic

1. Définir la liste des tags obligatoires et leurs valeurs autorisées.
2. Mesurer l'existant : *Azure Policy* › affectation en mode audit, ou requête Azure Resource Graph.

## Résolution

1. Utiliser les définitions intégrées :
   - « Exiger une balise et sa valeur sur les ressources » (effet *Deny*) pour les nouvelles ressources ;
   - « Hériter d'une balise du groupe de ressources en cas d'absence » (effet *Modify*) pour propager automatiquement le tag du groupe de ressources.
2. Affecter au niveau du groupe d'administration ou de l'abonnement, d'abord en effet **audit** pour mesurer l'impact.
3. Les stratégies *Modify* nécessitent une **identité managée** et une **tâche de remédiation** pour corriger les ressources existantes.
4. Communiquer aux équipes avant de passer en *Deny*.

## Vérification

Le tableau de conformité d'Azure Policy dépasse le seuil visé, et l'analyse des coûts peut être filtrée par tag.

## Escalader si

Certains services ne supportent pas les tags : exclure ces types de ressources de la stratégie.
