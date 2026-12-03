---
id: SUP-006
titre: "Surveiller l'expiration des certificats TLS"
categorie: "Supervision et observabilité > Alertes"
niveau: N2
faq: false
mots_cles: [expiration certificat, blackbox_exporter, probe_ssl_earliest_cert_expiry, supervision TLS, certificat expiré, Zabbix web certificate]
systemes: [Prometheus blackbox_exporter, Zabbix]
references: ["blackbox_exporter (module http_2xx)"]
maj: 2026-12
---

## Symptômes

Un certificat expiré provoque une panne (site, API, LDAPS, VPN) alors qu'il aurait pu être renouvelé à temps.

## Diagnostic

Lister tous les points de terminaison TLS : sites publics et internes, API, LDAPS (636), SMTP (587/465), VPN, interfaces d'administration, équilibreurs de charge.

## Résolution

**Prometheus + blackbox_exporter** :

```yaml
# prometheus.yml
- job_name: certificats
  metrics_path: /probe
  params: { module: [http_2xx] }
  static_configs:
    - targets: [https://www.entreprise.fr, https://glpi.entreprise.local, https://vpn.entreprise.fr]
  relabel_configs:
    - { source_labels: [__address__], target_label: __param_target }
    - { source_labels: [__param_target], target_label: instance }
    - { target_label: __address__, replacement: blackbox:9115 }
```

```yaml
# règle d'alerte
- alert: CertificatExpireSous21Jours
  expr: (probe_ssl_earliest_cert_expiry - time()) / 86400 < 21
  labels: { severity: warning }
```

Pour les services non HTTP, utiliser un module `tcp` avec `tls: true`.

**Zabbix** : élément `web.certificate.get` (agent 2) et modèle associé.

Compléter par un inventaire des certificats (date, propriétaire, procédure de renouvellement) dans GLPI.

## Vérification

Le tableau de bord liste tous les certificats avec le nombre de jours restants ; un certificat de test proche de l'expiration déclenche l'alerte.

## Escalader si

Certificats sans propriétaire identifié : à attribuer avant leur prochaine échéance.
