---
id: SUP-005
titre: "Être alerté avant qu'un disque soit plein (alerte prédictive)"
categorie: "Supervision et observabilité > Alertes"
niveau: N2
faq: false
mots_cles: [predict_linear, alerte disque, prévision remplissage, node_filesystem_avail_bytes, alerte prédictive, Zabbix timeleft]
systemes: [Prometheus, Zabbix]
references: ["Fonction PromQL predict_linear"]
maj: 2026-12
---

## Symptômes

Les alertes de disque à 90 % arrivent trop tard (remplissage rapide la nuit), ou au contraire des disques stables à 91 % génèrent du bruit en continu.

## Diagnostic

Un seuil fixe ne dit pas **quand** le disque sera plein. Une alerte utile répond à : « à ce rythme, le disque sera plein dans moins de X heures ».

## Résolution

**Prometheus** (règle d'alerte) :

```yaml
- alert: DisquePleinSous24h
  expr: |
    predict_linear(node_filesystem_avail_bytes{fstype!~"tmpfs|squashfs|overlay"}[6h], 24*3600) < 0
    and node_filesystem_avail_bytes{fstype!~"tmpfs|squashfs|overlay"} / node_filesystem_size_bytes < 0.20
  for: 30m
  labels: { severity: warning }
  annotations:
    summary: "{{ $labels.mountpoint }} sur {{ $labels.instance }} sera plein dans moins de 24 h"
```

Ajouter une alerte critique sur un horizon plus court (4 h) et garder un seuil fixe très haut (97 %) en filet de sécurité.

**Zabbix** : déclencheur utilisant la fonction `timeleft()` sur l'espace libre (les modèles récents incluent ce type de déclencheur).

Exclure les systèmes de fichiers techniques (tmpfs, squashfs des snaps, overlay des conteneurs).

## Vérification

Simuler un remplissage sur un système de fichiers de test (`fallocate`) : l'alerte se déclenche selon la prévision.

## Escalader si

Remplissages rapides récurrents : traiter la cause (journaux, sauvegardes : LIN-002).
