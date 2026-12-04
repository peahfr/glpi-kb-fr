---
id: NET-030
titre: "Cisco : sauvegarder la configuration d'un équipement réseau (manuel et automatique)"
categorie: "Réseau > Cisco IOS / IOS-XE"
niveau: N2
faq: false
mots_cles: [Cisco, sauvegarde configuration, copy running-config, archive, SCP, Oxidized, RANCID]
systemes: [Cisco IOS, Cisco IOS-XE, NX-OS]
references: ["https://www.cisco.com", "https://github.com/ytti/oxidized"]
maj: 2026-12
---

## Symptômes

Un commutateur est tombé en panne et il n'existe aucune copie récente de sa configuration ; ou une modification doit être précédée d'une sauvegarde.

## Diagnostic

Vérifier que la configuration en cours est bien enregistrée : `show archive config differences nvram:startup-config system:running-config` (ou comparer `show running-config` et `show startup-config`).

## Résolution

1. Enregistrer localement : `write memory` (ou `copy running-config startup-config`).
2. Copier vers un serveur :

```text
copy running-config scp://svc-backup@10.0.10.5/sw-core-01.cfg
```

(TFTP fonctionne aussi, mais transmet en clair.)

3. Archivage automatique à chaque `write memory` :

```text
archive
 path scp://svc-backup:<mot de passe>@10.0.10.5/$h-$t
 write-memory
```

4. Pour tout le parc : un outil comme **Oxidized** récupère régulièrement les configurations de tous les équipements (multi-constructeurs) et les versionne dans Git, avec l'historique des différences.

## Vérification

Le fichier de sauvegarde existe, est daté, et la restauration a été testée sur un équipement de laboratoire.

## Escalader si

Les configurations contiennent des secrets en clair (anciens `password 7`) : les remplacer par des `secret` chiffrés et protéger l'accès au dépôt des sauvegardes.
