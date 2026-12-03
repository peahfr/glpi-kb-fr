---
id: SUP-003
titre: "Alertmanager : les alertes ne sont pas envoyées"
categorie: "Supervision et observabilité > Prometheus"
niveau: N2
faq: false
mots_cles: [Alertmanager, alertes non reçues, route, receiver, inhibition, silence, SMTP, webhook, Teams, Slack]
systemes: [Prometheus, Alertmanager]
references: ["amtool check-config", "Interface Alertmanager (port 9093)"]
maj: 2026-12
---

## Symptômes

Une alerte est active dans Prometheus (*Alerts* : *Firing*) mais personne ne reçoit de notification.

## Diagnostic

1. Prometheus envoie-t-il à Alertmanager ? *Status > Runtime & Build Information* : Alertmanagers découverts.
2. Interface d'Alertmanager : l'alerte est-elle présente ? Un **silence** la masque-t-il ? Une règle d'**inhibition** ?
3. Routage : `amtool config routes test --config.file=alertmanager.yml severity=critical team=infra` indique le receveur choisi.
4. Journaux d'Alertmanager : erreurs d'envoi (SMTP refusé, webhook 4xx/5xx).

## Résolution

1. Valider la configuration : `amtool check-config alertmanager.yml`.
2. Corriger les correspondances d'étiquettes dans `route` (l'ordre et `continue` comptent).
3. SMTP : authentification, TLS, relais autorisé (voir IMP-006 pour Microsoft 365).
4. Webhooks Teams/Slack : URL à jour (les connecteurs ont pu changer), passerelle éventuelle.
5. Supprimer les silences expirés ou trop larges.
6. Tester de bout en bout : envoyer une alerte factice avec `amtool alert add test severity=critical`.

## Vérification

L'alerte de test arrive au bon destinataire.

## Escalader si

Besoin d'astreinte avec escalade et accusé de réception : outil dédié (PagerDuty, Opsgenie, Grafana OnCall, etc.).
