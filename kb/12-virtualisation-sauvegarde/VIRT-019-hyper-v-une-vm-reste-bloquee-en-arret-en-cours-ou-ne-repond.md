---
id: VIRT-019
titre: "Hyper-V : une VM reste bloquée en « Arrêt en cours » ou ne répond plus"
categorie: "Virtualisation et sauvegarde > Hyper-V"
niveau: N2
faq: false
mots_cles: [Hyper-V, VM bloquée, arrêt en cours, vmwp.exe, Stopping, processus de travail]
systemes: [Windows Server 2019 / 2022 / 2025, Hyper-V]
references: ["https://learn.microsoft.com/windows-server/virtualization/hyper-v/"]
maj: 2026-12
---

## Symptômes

Une VM affiche « Arrêt en cours » (*Stopping*) indéfiniment et ne peut être ni arrêtée ni démarrée depuis la console.

## Diagnostic

Chaque VM est servie par un processus `vmwp.exe` qui porte son identifiant (GUID).

```powershell
$id = (Get-VM -Name "SRV-APP01").Id
Get-CimInstance Win32_Process -Filter "Name='vmwp.exe'" |
  Where-Object { $_.CommandLine -match $id } | Select-Object ProcessId, CommandLine
```

## Résolution

1. Attendre quelques minutes (une sauvegarde ou une fusion de point de contrôle peut être en cours, VIRT-006).
2. Tenter un arrêt forcé : `Stop-VM -Name "SRV-APP01" -TurnOff -Force`.
3. Si rien ne bouge, terminer le processus de travail de **cette VM uniquement** : `Stop-Process -Id <ProcessId> -Force` (équivalent à couper l'alimentation de la VM).
4. Démarrer la VM et vérifier son système de fichiers.
5. Rechercher la cause : journaux *Hyper-V-Worker* et *Hyper-V-VMMS*, stockage lent ou plein, agent de sauvegarde.

## Vérification

La VM démarre et fonctionne normalement.

## Escalader si

Plusieurs VM se bloquent sur le même hôte : problème de stockage ou de l'hôte lui-même, planifier une maintenance.
