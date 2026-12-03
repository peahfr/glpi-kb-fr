---
id: ENTRA-005
titre: "Windows Autopilot : l'inscription d'un nouveau poste échoue"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Intune"
niveau: N2
faq: false
mots_cles: [Autopilot, OOBE, ESP, page d'état d'inscription, 0x80180014, hash matériel, profil Autopilot]
systemes: [Windows 11, Microsoft Intune]
references: ["Get-WindowsAutopilotInfo", "mdmdiagnosticstool.exe -area Autopilot -cab"]
maj: 2026-12
---

## Symptômes

Pendant la configuration initiale (OOBE) : l'écran de connexion de l'entreprise n'apparaît pas, la page d'état d'inscription (ESP) reste bloquée, ou erreur `0x80180014` / `0x80070774`.

## Diagnostic

1. Le poste est-il enregistré dans Autopilot avec un **profil attribué** (Intune > Appareils > Inscription Windows > Appareils) ?
2. `Shift + F10` pendant l'OOBE ouvre une invite : `mdmdiagnosticstool.exe -area Autopilot;TPM -cab C:\autopilot.cab` pour collecter les journaux.
3. Applications bloquantes dans l'ESP : laquelle reste en installation ?

## Causes probables

- Hash matériel non importé ou profil non attribué (groupe dynamique non encore évalué).
- `0x80180014` : appareil précédemment inscrit puis supprimé, ou restriction d'inscription (appareils personnels interdits).
- Application Win32 en échec qui bloque l'ESP.
- TPM non prêt / attestation impossible (mode *pré-provisionnement* ou *auto-déploiement*).

## Résolution

1. Importer le hash : `Install-Script Get-WindowsAutopilotInfo; Get-WindowsAutopilotInfo -Online` (ou via le fournisseur du matériel), attendre l'attribution du profil.
2. Supprimer l'ancien objet appareil dans Intune et Entra, puis réessayer.
3. Retirer de la liste des applications bloquantes de l'ESP celles qui ne sont pas indispensables.
4. Mettre à jour le firmware TPM / BIOS.
5. Réinitialiser le poste (`Shift + F10` > `systemreset -factoryreset`) et relancer l'OOBE.

## Vérification

L'utilisateur arrive sur son bureau avec les applications et stratégies attendues.

## Escalader si

Échec sur toute une série de postes neufs : vérifier les profils, les groupes et l'état du service Intune.
