---
id: ADS-020
titre: "Ajouter un contrôleur de domaine Windows Server 2025 et monter le niveau fonctionnel"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N3
faq: false
mots_cles: [Windows Server 2025, contrôleur de domaine, niveau fonctionnel, adprep, migration DC, Install-ADDSDomainController]
systemes: [Windows Server 2025, Active Directory]
references: ["https://learn.microsoft.com/windows-server/get-started/whats-new-windows-server-2025"]
maj: 2026-12
---

## Symptômes

Les contrôleurs de domaine tournent sur une version ancienne de Windows Server et doivent être remplacés.

## Diagnostic

```powershell
Get-ADDomain | Select-Object DomainMode
Get-ADForest | Select-Object ForestMode
Get-ADDomainController -Filter * | Select-Object Name, OperatingSystem
```

1. Niveau fonctionnel actuel : Windows Server 2025 exige un niveau de domaine et de forêt **au moins égal à Windows Server 2016** pour accueillir un DC.
2. Réplication SYSVOL en **DFS-R** (et non FRS) : `dfsrmig /getglobalstate`.
3. Santé : `dcdiag` et `repadmin /replsummary` sans erreur avant de commencer.

## Résolution

1. Installer le rôle : `Install-WindowsFeature AD-Domain-Services -IncludeManagementTools`.
2. Promouvoir dans le domaine existant : `Install-ADDSDomainController -DomainName entreprise.local -InstallDns`. La préparation du schéma (adprep) est réalisée automatiquement si le compte dispose des droits nécessaires.
3. Transférer les rôles FSMO, puis rétrograder les anciens DC un par un (ADS-019).
4. Une fois tous les DC sous la nouvelle version, monter les niveaux fonctionnels (`Set-ADDomainMode`, `Set-ADForestMode`). **Cette opération n'est pas réversible** en pratique : la planifier.

## Vérification

`Get-ADDomainController` ne liste plus que les nouveaux DC, `dcdiag` est propre, les postes s'authentifient normalement.

## Escalader si

Applications anciennes dépendantes de protocoles retirés (NTLMv1, chiffrements faibles) : tester avant de rétrograder les derniers anciens DC (ADS-024).
