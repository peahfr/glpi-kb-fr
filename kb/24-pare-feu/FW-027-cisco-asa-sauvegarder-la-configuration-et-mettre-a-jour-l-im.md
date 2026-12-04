---
id: FW-027
titre: "Cisco ASA : sauvegarder la configuration et mettre à jour l'image"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco ASA, sauvegarde, mise à jour, boot system, image, copy running-config, ASDM]
systemes: [Cisco ASA 9.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un avis de sécurité Cisco impose une mise à jour, ou une sauvegarde est nécessaire avant une modification.

## Diagnostic

```text
show version
show bootvar
dir disk0:
```

Vérifier dans les notes de version le **chemin de mise à jour** (versions intermédiaires éventuelles) et la compatibilité ASDM.

## Résolution

1. Sauvegarder :

```text
copy running-config tftp://10.0.10.5/asa-siege-2026-12-04.cfg
```

(ou `backup` selon la version, qui inclut certificats et clés).

2. Copier la nouvelle image et la déclarer :

```text
copy tftp://10.0.10.5/asa9-xx-smp-k8.bin disk0:
configure terminal
boot system disk0:/asa9-xx-smp-k8.bin
write memory
```

3. En failover : mettre à jour le standby, recharger, basculer, puis mettre à jour l'autre unité (procédure sans interruption décrite dans les notes de version).
4. `reload` dans la fenêtre de maintenance.

## Vérification

`show version` affiche la nouvelle version, `show failover` est revenu à la normale, et les tunnels et VPN nomades fonctionnent.

## Escalader si

L'ASA ne démarre pas sur la nouvelle image : console, mode ROMMON, démarrage sur l'ancienne image.
