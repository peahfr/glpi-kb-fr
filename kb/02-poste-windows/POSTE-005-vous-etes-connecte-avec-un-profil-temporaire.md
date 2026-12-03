---
id: POSTE-005
titre: "« Vous êtes connecté avec un profil temporaire »"
categorie: "Poste de travail Windows > Profils utilisateurs"
niveau: N2
faq: false
mots_cles: [profil temporaire, profil corrompu, ProfileList, .bak, "Impossible de vous connecter à votre compte", TEMP]
systemes: [Windows 10/11]
references: ["HKLM\\SOFTWARE\\Microsoft\\Windows NT\\CurrentVersion\\ProfileList"]
maj: 2026-12
---

## Symptômes

À l'ouverture de session : « Nous ne pouvons pas nous connecter à votre compte » / « Vous êtes connecté avec un profil temporaire ». Le bureau est vide, les fichiers semblent avoir disparu.

## Diagnostic

1. Rassurer l'utilisateur : ses fichiers sont normalement toujours dans `C:\Users\<login>`.
2. Fermer la session de l'utilisateur, ouvrir une session **administrateur**.
3. Récupérer le SID : `wmic useraccount where name='jdupont' get sid` (ou `Get-ADUser jdupont | Select SID`).
4. Ouvrir `regedit` > `HKLM\SOFTWARE\Microsoft\Windows NT\CurrentVersion\ProfileList` et chercher la clé du SID, éventuellement en double avec un suffixe `.bak`.

## Causes probables

- Profil verrouillé par un antivirus ou un processus au moment de la connexion.
- Clé de registre du profil endommagée après une coupure brutale.
- Disque plein.

## Résolution

1. **Faire une sauvegarde de la clé ProfileList** (Fichier > Exporter).
2. Si deux clés existent (`S-1-5-21-…` et `S-1-5-21-….bak`) : renommer celle sans `.bak` en `.old`, retirer le `.bak` de l'autre.
3. Dans la clé retenue, vérifier que `ProfileImagePath` pointe vers `C:\Users\jdupont`, mettre `State` à `0` et `RefCount` à `0`.
4. Redémarrer et ouvrir la session de l'utilisateur.
5. Si le profil reste inutilisable : renommer `C:\Users\jdupont` en `jdupont.old`, supprimer la clé du SID, laisser Windows recréer le profil, puis copier documents, bureau et favoris depuis `jdupont.old`.

## Vérification

La session s'ouvre avec le fond d'écran, les fichiers et les paramètres de l'utilisateur.

## Escalader si

Le problème revient sur plusieurs postes ou dans un environnement à profils itinérants/FSLogix (ADS-011).
