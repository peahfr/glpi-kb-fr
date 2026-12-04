---
id: ADS-023
titre: "Windows Server : disque C: plein, libérer de l'espace sans risque"
categorie: "Windows Server et Active Directory > Maintenance"
niveau: N2
faq: false
mots_cles: [disque plein, Windows Server, WinSxS, DISM, clichés instantanés, journaux IIS, TreeSize]
systemes: [Windows Server 2016 / 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/windows-hardware/manufacture/desktop/clean-up-the-winsxs-folder"]
maj: 2026-12
---

## Symptômes

Alerte d'espace disque sur le C: d'un serveur ; services qui s'arrêtent, mises à jour impossibles.

## Diagnostic

1. Repérer les gros dossiers : outil de type TreeSize ou WizTree, ou PowerShell :

```powershell
Get-ChildItem C:\ -Directory -Force -ErrorAction SilentlyContinue |
  ForEach-Object { [pscustomobject]@{ Dossier=$_.FullName; Go=[math]::Round((Get-ChildItem $_.FullName -Recurse -File -Force -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum/1GB,2) } } |
  Sort-Object Go -Descending | Select-Object -First 10
```

2. Magasin de composants : `Dism /Online /Cleanup-Image /AnalyzeComponentStore`.
3. Clichés instantanés stockés sur C: : `vssadmin list shadowstorage`.

## Résolution

1. **Ne jamais supprimer à la main** le contenu de `C:\Windows\WinSxS` ou `C:\Windows\Installer`.
2. Nettoyer le magasin de composants : `Dism /Online /Cleanup-Image /StartComponentCleanup`.
3. Journaux applicatifs : IIS (`C:\inetpub\logs\LogFiles`), journaux d'applications métier ; mettre en place une rotation.
4. Cache des mises à jour : arrêter le service `wuauserv`, vider `C:\Windows\SoftwareDistribution\Download`, redémarrer le service.
5. Déplacer les clichés instantanés ou les données applicatives vers un autre volume.
6. Disque virtuel : agrandir le disque (VIRT, AZ-007, AWS-007) puis la partition.

## Vérification

L'espace libre dépasse 15 à 20 % et l'alerte disparaît.

## Escalader si

Un dossier grossit très vite sans raison connue : identifier le processus qui écrit (Process Monitor) avant de nettoyer.
