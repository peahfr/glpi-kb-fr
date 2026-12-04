---
id: SUP-016
titre: "Être alerté quand une sauvegarde ou une tâche planifiée ne s'est pas exécutée"
categorie: "Supervision et observabilité > Disponibilité"
niveau: N2
faq: false
mots_cles: [sauvegarde non exécutée, tâche planifiée, cron, heartbeat, push monitor, dead man switch, supervision]
systemes: [Uptime Kuma, Prometheus, Zabbix, cron, Veeam]
references: ["https://github.com/louislam/uptime-kuma"]
maj: 2026-12
---

## Symptômes

Une sauvegarde ou un script nocturne a cessé de tourner depuis des semaines sans que personne ne s'en aperçoive (aucune erreur, puisqu'il ne s'exécute plus du tout).

## Diagnostic

Superviser les **échecs** ne suffit pas : il faut détecter l'**absence de succès**. Principe du « battement de cœur » : la tâche signale chaque réussite, et l'outil alerte s'il ne reçoit rien dans le délai prévu.

## Résolution

1. **Uptime Kuma** (SUP-011) : créer une sonde de type *Push* (avec une période de 24 h 30 pour une tâche quotidienne) ; la tâche appelle l'URL fournie à la fin, uniquement en cas de succès :

```bash
/usr/local/bin/sauvegarde.sh && curl -fsS -m 10 "https://kuma.entreprise.local/api/push/<jeton>?status=up&msg=OK"
```

2. **Prometheus** : métrique d'horodatage du dernier succès (SUP-012) et alerte si `time() - backup_last_success_timestamp_seconds > 93600`.
3. **Veeam** : notifications par e-mail de chaque job, et rapport quotidien relu ; pour plus de sûreté, combiner avec une alerte d'absence.
4. Lister toutes les tâches critiques (sauvegardes, exports, purges, renouvellements de certificats) et leur appliquer ce principe.

## Vérification

En désactivant la tâche de test, l'alerte arrive après le délai prévu.

## Escalader si

Une sauvegarde n'a pas tourné depuis longtemps : vérifier immédiatement la dernière restauration possible (VIRT-008).
