---
id: FW-046
titre: "Envoyer les journaux du pare-feu vers un syslog ou un SIEM"
categorie: "Pare-feu > Méthodes"
niveau: N2
faq: false
mots_cles: [syslog, SIEM, journaux pare-feu, Wazuh, Graylog, rétention, NIS2, conformité]
systemes: [FortiGate, Cisco ASA, Palo Alto, Stormshield, pfSense, OPNsense]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Les journaux du pare-feu ne sont conservés que quelques jours sur l'équipement : impossible de retracer un incident ancien ou de répondre à une exigence de conservation.

## Diagnostic

1. Volume de journaux par jour (pour dimensionner le stockage).
2. Exigences : durée de conservation (souvent 6 mois à 1 an selon la politique et la réglementation applicable), intégrité, horodatage fiable (NTP sur tous les équipements).

## Résolution

1. Déployer un collecteur (Graylog, Wazuh, Elastic, ou le SIEM existant) dans un réseau d'administration.
2. Configurer l'envoi depuis le pare-feu : syslog sur TCP ou TLS de préférence à UDP, format structuré si disponible (CEF, LEEF, JSON).
3. Journaliser au minimum : refus, connexions VPN, authentifications d'administration, modifications de configuration.
4. Créer quelques alertes utiles : connexion administrateur hors heures, échecs VPN en rafale, modification de règle.
5. Restreindre l'accès aux journaux et sauvegarder le stockage.

## Vérification

Un événement de test (connexion administrateur) apparaît dans le SIEM en moins d'une minute, avec l'heure exacte.

## Escalader si

Volume trop important pour le collecteur : filtrer à la source (ne pas journaliser les flux autorisés sans intérêt) plutôt que de perdre des événements.
