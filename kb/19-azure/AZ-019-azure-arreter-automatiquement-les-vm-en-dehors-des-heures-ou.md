---
id: AZ-019
titre: "Azure : arrêter automatiquement les VM en dehors des heures ouvrées"
categorie: "Microsoft Azure > Coûts"
niveau: N2
faq: false
mots_cles: [arrêt automatique, auto-shutdown, coûts Azure, VM hors heures, Azure Automation, Logic Apps, tags]
systemes: [Azure Virtual Machines, Azure Automation, Logic Apps]
references: ["https://learn.microsoft.com/azure/virtual-machines/auto-shutdown-vm"]
maj: 2026-12
---

## Symptômes

Des VM de test, de développement ou de formation tournent la nuit et le week-end et pèsent sur la facture (AZ-005).

## Diagnostic

1. Lister les VM concernées (tag `environnement=dev`, groupe de ressources).
2. Rappel : une VM **arrêtée depuis le système** reste facturée en calcul ; seule une VM **libérée** (*Arrêté (libéré)*) ne l'est plus (les disques restent facturés).

## Résolution

1. Arrêt simple : sur chaque VM, *Opérations › Arrêt automatique* (heure, fuseau horaire, notification). Il libère la VM.
2. Arrêt **et** démarrage planifiés pour un ensemble de VM : runbook Azure Automation ou Logic App avec une **identité managée** disposant du rôle *Virtual Machine Contributor* sur le périmètre, ciblant les VM par tag (par exemple `horaire=8h-19h`).
3. Prévenir les utilisateurs et prévoir une exception (tag) pour les VM qui doivent rester allumées.
4. Pour les VM de production qui tournent en permanence : réservations ou plan d'économies.

## Vérification

Le lendemain, les VM sont à l'état *Arrêté (libéré)* aux heures prévues, et l'analyse des coûts montre la baisse.

## Escalader si

Des traitements nocturnes tournent sur ces VM : les identifier avant d'activer l'arrêt.
