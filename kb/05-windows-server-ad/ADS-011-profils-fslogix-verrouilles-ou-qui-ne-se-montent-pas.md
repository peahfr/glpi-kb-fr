---
id: ADS-011
titre: "Profils FSLogix verrouillés ou qui ne se montent pas"
categorie: "Windows Server et Active Directory > Services Bureau à distance"
niveau: N3
faq: false
mots_cles: [FSLogix, conteneur de profil, VHDX verrouillé, profil temporaire RDS, frx, AVD, profil itinérant]
systemes: [Windows Server 2019+, Azure Virtual Desktop]
references: ["C:\\ProgramData\\FSLogix\\Logs\\Profile", "frx list-redirects"]
maj: 2026-12
---

## Symptômes

L'utilisateur RDS/AVD obtient un profil temporaire ou un message FSLogix « The virtual disk is already in use » / « Access is denied ».

## Diagnostic

1. Journaux : `C:\ProgramData\FSLogix\Logs\Profile\Profile-AAAAMMJJ.log` sur l'hôte (chercher *ERROR*).
2. Le VHDX est-il monté sur un autre hôte (session non fermée) ? Sur le partage : Gestion de l'ordinateur > Fichiers ouverts, ou `Get-SmbOpenFile | Where Path -like "*jdupont*"`.
3. Droits NTFS du partage de profils (utilisateur créateur propriétaire).

## Causes probables

- Session restée ouverte ou mal fermée sur un autre hôte.
- Conteneur plein (taille max atteinte).
- Droits sur le partage modifiés.
- Antivirus qui analyse les VHDX.

## Résolution

1. Fermer la session fantôme sur l'autre hôte (`logoff`), ou fermer le fichier ouvert sur le serveur de fichiers.
2. Augmenter la taille (`SizeInMBs`) ou nettoyer le conteneur (caches Teams/navigateur exclus via `redirections.xml`).
3. Restaurer les droits recommandés sur le partage (Créateur propriétaire : Modification sur sous-dossiers et fichiers ; Utilisateurs : création de dossier sur ce dossier uniquement).
4. Exclure `*.vhd`, `*.vhdx` et le partage des analyses antivirus en temps réel.

## Vérification

À la connexion, le journal FSLogix indique le montage réussi du conteneur et le profil est complet.

## Escalader si

Corruption du VHDX : restaurer le conteneur depuis la sauvegarde.
