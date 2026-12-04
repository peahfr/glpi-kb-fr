---
id: ADS-021
titre: "Serveur de fichiers : appliquer des quotas et bloquer certains types de fichiers (FSRM)"
categorie: "Windows Server et Active Directory > Serveur de fichiers"
niveau: N2
faq: false
mots_cles: [FSRM, quota, filtrage de fichiers, serveur de fichiers, New-FsrmQuota, rançongiciel]
systemes: [Windows Server 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/windows-server/storage/fsrm/fsrm-overview"]
maj: 2026-12
---

## Symptômes

Un partage se remplit sans contrôle (vidéos, archives personnelles), ou on souhaite empêcher le stockage de certains types de fichiers.

## Diagnostic

1. Espace consommé par dossier : *Gestionnaire de ressources du serveur de fichiers* › *Rapports de stockage* (fichiers volumineux, fichiers en double, par propriétaire).
2. Vérifier que le rôle est installé : `Get-WindowsFeature FS-Resource-Manager`.

## Résolution

1. Installer : `Install-WindowsFeature FS-Resource-Manager -IncludeManagementTools`.
2. Quota sur un dossier (souple pour avertir, strict pour bloquer) :

```powershell
New-FsrmQuota -Path "D:\Partages\Compta" -Size 200GB -Description "Ticket 4127"
```

3. Filtrage de fichiers (par exemple exécutables et vidéos sur un partage bureautique) : modèles de filtres dans la console, en commençant en mode **passif** (alerte seulement).
4. Configurer les notifications par e-mail vers le support et le propriétaire du partage.

## Vérification

Le rapport d'utilisation reflète le quota ; un test de copie au-delà du quota strict est refusé avec un message clair.

## Escalader si

Utilisation des filtres FSRM contre les rançongiciels : complément utile mais pas suffisant, voir SEC-003 et VIRT-010.
