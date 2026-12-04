---
id: SUP-011
titre: "Surveiller simplement la disponibilité de sites et de services (Uptime Kuma)"
categorie: "Supervision et observabilité > Disponibilité"
niveau: N2
faq: false
mots_cles: [Uptime Kuma, disponibilité, supervision HTTP, certificat, alerte, page de statut, Docker]
systemes: [Uptime Kuma, Docker]
references: ["https://github.com/louislam/uptime-kuma"]
maj: 2026-12
---

## Symptômes

L'équipe apprend les pannes de l'intranet, du site public ou de GLPI par les utilisateurs, faute de supervision.

## Diagnostic

Besoin minimal : vérifier régulièrement qu'un service répond (HTTP, port TCP, ping, DNS), alerter rapidement, et surveiller l'expiration des certificats.

## Résolution

1. Déployer Uptime Kuma (outil libre, une seule application) :

```bash
docker run -d --restart=unless-stopped -p 3001:3001 \
  -v uptime-kuma:/app/data --name uptime-kuma louislam/uptime-kuma:1
```

(Placer l'interface derrière un reverse proxy avec authentification, et ne pas l'exposer sur Internet.)

2. Créer les sondes : HTTP(S) avec mot-clé attendu dans la page, TCP pour les ports applicatifs, DNS, ping.
3. Activer l'alerte d'expiration de certificat (SUP-006).
4. Configurer les notifications (e-mail, Teams, Slack, SMS) et éviter le bruit : plusieurs échecs consécutifs avant d'alerter.
5. Optionnel : page de statut pour les utilisateurs.

## Vérification

En arrêtant volontairement un service de test, l'alerte arrive en moins de deux minutes.

## Escalader si

Besoin de métriques détaillées (CPU, disque, applicatif) : passer à une supervision complète (SUP-001, SUP-004).
