---
id: FW-042
titre: "pfSense / OPNsense : sauvegarder la configuration et mettre à jour sans risque"
categorie: "Pare-feu > pfSense et OPNsense"
niveau: N2
faq: false
mots_cles: [pfSense, OPNsense, mise à jour, sauvegarde, config.xml, firmware, snapshot]
systemes: [pfSense 2.7+, OPNsense 24.x+]
references: ["https://docs.opnsense.org", "https://docs.netgate.com"]
maj: 2026-12
---

## Symptômes

Une nouvelle version corrige des vulnérabilités, ou une modification importante est prévue.

## Diagnostic

1. Lire les notes de version (changements, paquets retirés, version minimale).
2. Lister les paquets ou plugins installés : certains ne suivent pas immédiatement la nouvelle version.

## Résolution

1. **Sauvegarder** : *Diagnostics › Backup & Restore* (pfSense) ou *System › Configuration › Backups* (OPNsense) ; le fichier `config.xml` contient toute la configuration, à chiffrer et à stocker hors du pare-feu.
2. Sur ZFS, créer un instantané de démarrage (*boot environment*) quand l'option existe, pour revenir en arrière en un redémarrage.
3. Mettre à jour : *System › Update* (pfSense) ou *System › Firmware* (OPNsense), pendant une fenêtre de maintenance.
4. En cluster CARP : mettre à jour le secondaire, vérifier, basculer, puis mettre à jour le primaire.

## Vérification

La version affichée est la nouvelle, les tunnels VPN remontent, les règles et la translation fonctionnent.

## Escalader si

Le pare-feu ne redémarre plus : démarrer sur l'instantané précédent ou réinstaller puis restaurer `config.xml`.
