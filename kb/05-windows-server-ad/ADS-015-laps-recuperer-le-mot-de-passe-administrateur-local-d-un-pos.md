---
id: ADS-015
titre: "LAPS : récupérer le mot de passe administrateur local d'un poste"
categorie: "Windows Server et Active Directory > Sécurité"
niveau: N2
faq: false
mots_cles: [LAPS, Windows LAPS, mot de passe administrateur local, Get-LapsADPassword, Get-LapsAADPassword, rotation]
systemes: [Windows 10/11, Windows Server 2019+]
references: ["Get-LapsADPassword", "Reset-LapsPassword"]
maj: 2026-12
---

## Symptômes

Un technicien a besoin du compte administrateur local d'un poste (poste hors domaine, réparation, relation d'approbation rompue).

## Diagnostic

Vérifier que le poste est géré par **Windows LAPS** (stockage dans l'AD ou dans Entra ID) et que le technicien a le droit de lecture du mot de passe (délégation sur l'OU ou rôle Entra).

## Résolution

**Stockage Active Directory** :

```powershell
Get-LapsADPassword -Identity PC-0042 -AsPlainText
```

**Stockage Microsoft Entra ID** : centre d'administration Entra / Intune > **Appareils** > le poste > **Mot de passe administrateur local**, ou :

```powershell
Get-LapsAADPassword -DeviceIds PC-0042 -IncludePasswords -AsPlainText
```

Après utilisation, forcer la rotation sur le poste (ou attendre l'expiration post-authentification si elle est configurée) :

```powershell
Reset-LapsPassword
```

Si LAPS n'est pas encore déployé : c'est une priorité de sécurité (un mot de passe admin local identique partout permet une propagation latérale).

## Vérification

Le technicien ouvre une session avec `.\Administrateur` (ou le compte géré configuré) ; le mot de passe a changé ensuite.

## Escalader si

Aucun mot de passe stocké pour le poste : vérifier la stratégie LAPS (GPO / Intune) et les journaux `Microsoft-Windows-LAPS/Operational`.
