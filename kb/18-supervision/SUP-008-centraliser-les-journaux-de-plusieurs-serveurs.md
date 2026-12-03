---
id: SUP-008
titre: "Centraliser les journaux de plusieurs serveurs"
categorie: "Supervision et observabilité > Journaux"
niveau: N2
faq: false
mots_cles: [centralisation des journaux, rsyslog, Loki, Promtail, Grafana Alloy, Elasticsearch, Windows Event Forwarding, SIEM, rétention]
systemes: [Linux, Windows, Grafana Loki, ELK]
references: ["man rsyslog.conf", "Documentation Grafana Loki"]
maj: 2026-12
---

## Symptômes

Pour comprendre un incident, il faut se connecter serveur par serveur ; journaux perdus quand un serveur est reconstruit ou compromis.

## Diagnostic

Définir : quelles sources (systèmes, applications, pare-feu, équipements réseau, Windows), quelle rétention (légale, sécurité : souvent 6 à 12 mois), qui consulte, et quel outil existe déjà.

## Résolution

**Option simple : rsyslog vers un serveur central**

```
# sur chaque client : /etc/rsyslog.d/90-central.conf
*.* @@logs.entreprise.local:514        # @@ = TCP ; préférer TLS (port 6514) en production
```

Côté serveur : module `imtcp`, un fichier par hôte (`template` avec `%HOSTNAME%`), rotation (LIN-018).

**Option moderne : Grafana Loki** — agent (Grafana Alloy) sur les serveurs, requêtes LogQL dans Grafana, corrélation avec les métriques Prometheus.

**Option recherche avancée / SIEM : ELK / OpenSearch** — plus puissant, plus gourmand (MW-007 pour l'exploitation d'Elasticsearch).

**Windows** : Windows Event Forwarding vers un collecteur, ou agent du SIEM.

Dans tous les cas : horloges synchronisées (LIN-016), transport chiffré, accès restreint (les journaux contiennent des données sensibles), journaux de sécurité prioritaires (SEC-013).

## Vérification

Un événement généré sur un serveur (`logger "test centralisation"`) apparaît dans l'outil central en quelques secondes.

## Escalader si

Obligations réglementaires de conservation et d'intégrité : faire valider l'architecture par la sécurité/DPO.
