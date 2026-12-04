---
id: SUP-013
titre: "Loki : les journaux d'un serveur n'arrivent pas (Alloy ou Promtail)"
categorie: "Supervision et observabilité > Journaux"
niveau: N2
faq: false
mots_cles: [Loki, Grafana Alloy, Promtail, journaux, logs, LogQL, collecte]
systemes: [Grafana Loki, Grafana Alloy, Promtail, Linux]
references: ["https://grafana.com/docs/loki/latest/", "https://grafana.com/docs/alloy/latest/"]
maj: 2026-12
---

## Symptômes

Dans Grafana (Explore › Loki), aucun journal récent n'apparaît pour un serveur.

## Diagnostic

1. Agent de collecte en marche ? `systemctl status alloy` (ou `promtail` sur les installations plus anciennes ; Promtail est déprécié au profit de Grafana Alloy).
2. Journaux de l'agent : `journalctl -u alloy -n 100` (erreurs de permission, de connexion, de format).
3. Le compte de l'agent peut-il lire les fichiers ou le journal systemd (groupes `adm`, `systemd-journal`) ?
4. Requête dans Grafana : `{host="srv01"}` sur la dernière heure ; vérifier les étiquettes réellement envoyées.

## Causes probables

- Agent arrêté ou mal configuré (chemins de fichiers incorrects).
- Droits de lecture insuffisants.
- Loki injoignable (pare-feu, URL, authentification).
- Limite de débit ou de taille atteinte côté Loki (erreur 429 dans les journaux de l'agent).
- Horodatages trop anciens rejetés.

## Résolution

1. Corriger la configuration de l'agent (cibles, étiquettes, URL de Loki).
2. Ajouter le compte de l'agent aux groupes nécessaires.
3. Ouvrir le flux vers Loki (port 3100 par défaut).
4. Ajuster les limites d'ingestion de Loki si l'erreur 429 apparaît.
5. Pour une nouvelle installation, utiliser directement Alloy.

## Vérification

`{host="srv01"}` affiche des journaux de la dernière minute.

## Escalader si

Volume de journaux très élevé : définir quoi conserver, et pendant combien de temps, avant d'augmenter le stockage.
