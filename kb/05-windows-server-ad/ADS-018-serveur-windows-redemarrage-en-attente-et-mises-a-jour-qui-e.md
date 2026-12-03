---
id: ADS-018
titre: "Serveur Windows : redémarrage en attente et mises à jour qui échouent"
categorie: "Windows Server et Active Directory > Mises à jour"
niveau: N2
faq: false
mots_cles: [redémarrage en attente, pending reboot, mise à jour serveur échoue, CBS, PendingFileRenameOperations, fenêtre de maintenance]
systemes: [Windows Server 2016+]
references: ["HKLM\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Component Based Servicing\\RebootPending"]
maj: 2026-12
---

## Symptômes

Les installations de rôles ou de mises à jour échouent avec « Un redémarrage est en attente », ou le serveur reste en retard de plusieurs mois de correctifs.

## Diagnostic

```powershell
$cles = @(
 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\Component Based Servicing\RebootPending',
 'HKLM:\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate\Auto Update\RebootRequired'
)
$cles | ForEach-Object { "{0} : {1}" -f $_, (Test-Path $_) }
(Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Control\Session Manager' -Name PendingFileRenameOperations -EA SilentlyContinue) -ne $null
Get-HotFix | Sort InstalledOn -Descending | Select -First 5
```

## Résolution

1. Planifier un redémarrage dans une fenêtre de maintenance (prévenir les utilisateurs du service).
2. Après redémarrage, relancer les mises à jour ; en cas d'échec, appliquer la réparation DISM/SFC (POSTE-011) puis la réinitialisation des composants Windows Update (POSTE-003).
3. Mettre en place une **fenêtre de maintenance mensuelle** documentée (groupes WSUS/Intune/Azure Update Manager par criticité : test → non critiques → critiques).

## Vérification

Aucune clé de redémarrage en attente ; `Get-HotFix` montre le dernier cumulatif du mois.

## Escalader si

Serveur qui ne redémarre pas correctement après mise à jour : restauration ou désinstallation de la KB depuis WinRE (POSTE-013).
