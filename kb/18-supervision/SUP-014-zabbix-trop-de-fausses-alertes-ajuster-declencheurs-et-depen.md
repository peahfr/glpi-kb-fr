---
id: SUP-014
titre: "Zabbix : trop de fausses alertes, ajuster déclencheurs et dépendances"
categorie: "Supervision et observabilité > Zabbix"
niveau: N2
faq: false
mots_cles: [Zabbix, trigger, déclencheur, dépendance, hystérésis, fausse alerte, maintenance]
systemes: [Zabbix 7.x]
references: ["https://www.zabbix.com/documentation/current/fr/manual"]
maj: 2026-12
---

## Symptômes

L'équipe reçoit des dizaines d'alertes Zabbix pour un seul incident (un commutateur coupé déclenche une alerte par serveur), ou des alertes qui clignotent.

## Diagnostic

1. Tableau de bord *Problèmes* : quels déclencheurs génèrent le plus d'événements sur 30 jours ?
2. Déclencheurs sensibles à un seul relevé (une mesure au-dessus du seuil suffit à alerter).
3. Absence de **dépendances** entre équipements (le serveur dépend du commutateur, qui dépend du routeur).

## Résolution

1. **Dépendances** : configurer la dépendance des déclencheurs d'hôtes vers le déclencheur de l'équipement réseau amont ; seule l'alerte de l'équipement amont est alors émise.
2. **Expressions plus robustes** : utiliser des fonctions sur une période plutôt qu'une valeur instantanée, par exemple `min(/srv01/system.cpu.util,5m)>90`.
3. **Hystérésis** : une expression de rétablissement différente (seuil plus bas) évite le clignotement.
4. **Périodes de maintenance** pour les interventions planifiées.
5. Revoir la sévérité et les destinataires de chaque action (SUP-007).

## Vérification

Une coupure simulée de l'équipement amont ne génère plus qu'une seule alerte ; le volume d'alertes hebdomadaire baisse.

## Escalader si

Des alertes critiques sont ignorées faute de pertinence : refaire un atelier de revue des alertes avec l'équipe.
