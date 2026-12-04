---
id: VIRT-022
titre: "NAS Synology : volume dégradé ou disque en panne"
categorie: "Virtualisation et sauvegarde > Stockage"
niveau: N2
faq: false
mots_cles: [Synology, NAS, volume dégradé, disque en panne, SHR, RAID, Gestionnaire de stockage]
systemes: [Synology DSM 7.x]
references: ["https://kb.synology.com"]
maj: 2026-12
---

## Symptômes

Le NAS émet un bip, envoie une alerte « Volume dégradé », ou un disque apparaît « En panne » ou « Critique ».

## Diagnostic

1. DSM › *Gestionnaire de stockage* : état du pool et de chaque disque (numéro de baie, modèle, état SMART).
2. Type de protection (SHR, RAID 1, 5, 6) : combien de disques peuvent encore tomber sans perte ?
3. Dernière sauvegarde **hors du NAS** : date et état.

## Résolution

1. Si la sauvegarde externe n'est pas récente, **sauvegarder d'abord** les données critiques : un second disque peut lâcher pendant la reconstruction.
2. Remplacer le disque en panne par un disque de capacité égale ou supérieure, compatible (liste de compatibilité Synology).
3. *Gestionnaire de stockage* › pool › **Réparer** et sélectionner le nouveau disque ; la reconstruction peut durer de nombreuses heures.
4. Éviter les opérations lourdes pendant la reconstruction.

## Vérification

Le pool revient à l'état « Sain » et tous les disques sont « Normal ».

## Escalader si

Deux disques en panne sur un RAID 5 / SHR à une seule tolérance : arrêter toute écriture et contacter le support Synology ou un spécialiste de la récupération de données.
