---
id: AZ-004
titre: "Azure : déploiement refusé par une stratégie (RequestDisallowedByPolicy)"
categorie: "Microsoft Azure > Abonnements et gouvernance"
niveau: N2
faq: false
mots_cles: [Azure Policy, RequestDisallowedByPolicy, stratégie refus, tags obligatoires, régions autorisées, exemption, conformité]
systemes: [Azure Policy]
references: ["az policy state list", "Portail > Stratégie > Conformité"]
maj: 2026-12
---

## Symptômes

`RequestDisallowedByPolicy: Resource 'x' was disallowed by policy. Policy identifiers: '…'`.

## Diagnostic

1. Le message contient le **nom de l'affectation** et de la **définition** de stratégie : les ouvrir dans le portail (*Stratégie > Affectations*).
2. Raisons fréquentes : région non autorisée, tag obligatoire manquant (`CostCenter`, `Owner`), taille de VM interdite, IP publique interdite, chiffrement ou TLS minimal exigé, ressource non autorisée.

## Résolution

1. **Se conformer** : ajouter les tags requis, choisir une région autorisée, désactiver l'accès public, appliquer la configuration demandée (c'est la règle d'architecture de l'entreprise).
2. Dans Terraform : définir les tags par défaut au niveau du provider (`default_tags` n'existe pas pour azurerm ; utiliser une variable `tags` commune à toutes les ressources).
3. Besoin légitime d'exception : demander une **exemption** documentée et limitée dans le temps sur l'étendue précise (pas la désactivation de la stratégie).
4. Tester l'effet d'une nouvelle stratégie en mode `Audit` avant `Deny`.

## Vérification

Le déploiement passe et la ressource apparaît conforme dans *Stratégie > Conformité*.

## Escalader si

Stratégie qui bloque un besoin métier récurrent : faire évoluer la définition avec l'équipe gouvernance cloud.
