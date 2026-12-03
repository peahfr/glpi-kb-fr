---
id: LIN-030
titre: "Vérifier l'état de santé d'un disque (SMART, NVMe)"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [SMART, smartctl, disque défaillant, secteurs réalloués, nvme smart-log, usure SSD]
systemes: [Debian, Ubuntu, RHEL, serveurs physiques]
references: ["man smartctl", "man nvme"]
maj: 2026-12
---

## Symptômes

Erreurs d'entrée/sortie dans `dmesg`, lenteurs, système de fichiers passé en lecture seule, alerte RAID.

## Diagnostic

```bash
apt install smartmontools nvme-cli
smartctl -H /dev/sda                     # verdict global PASSED / FAILED
smartctl -a /dev/sda                     # attributs détaillés
nvme smart-log /dev/nvme0                # disques NVMe
smartctl -t short /dev/sda               # lancer un test (puis -a pour le résultat)
```

Attributs à surveiller (disques SATA) : `Reallocated_Sector_Ct`, `Current_Pending_Sector`, `Offline_Uncorrectable` (toute valeur non nulle qui augmente = remplacement à prévoir), `UDMA_CRC_Error_Count` (souvent un câble). NVMe : `percentage_used`, `media_errors`, `critical_warning`.

Derrière un contrôleur RAID matériel : `smartctl -a -d megaraid,0 /dev/sda` ou outils constructeur (iDRAC, iLO, perccli, ssacli).

## Résolution

1. Disque en dégradation : sauvegarder immédiatement les données importantes.
2. Planifier le remplacement (LIN-029 en RAID logiciel).
3. Activer la surveillance continue : `smartd` (`/etc/smartd.conf` : `DEVICESCAN -a -m admin@entreprise.fr`) ou export Prometheus.

## Vérification

Après remplacement, `smartctl -H` affiche PASSED et les compteurs sont à zéro.

## Escalader si

Disque sous garantie constructeur : ouvrir le dossier avec le rapport SMART.
