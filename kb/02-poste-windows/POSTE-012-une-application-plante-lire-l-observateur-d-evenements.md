---
id: POSTE-012
titre: "Une application plante : lire l'Observateur d'événements"
categorie: "Poste de travail Windows > Stabilité"
niveau: N2
faq: false
mots_cles: [application plante, crash, Observateur d'événements, événement 1000, Application Error, module défaillant, fiabilité]
systemes: [Windows 10/11]
references: ["perfmon /rel", "eventvwr.msc"]
maj: 2026-12
---

## Symptômes

Une application se ferme brutalement, affiche « a cessé de fonctionner » ou ne s'ouvre plus.

## Diagnostic

1. **Moniteur de fiabilité** : `perfmon /rel` — vue chronologique des plantages, très parlante pour l'utilisateur et le technicien.
2. **Observateur d'événements** (`eventvwr.msc`) > Journaux Windows > **Application** : événements **1000** (*Application Error*) et **1026** (*.NET Runtime*).
3. Relever **le nom du module défaillant** (*Faulting module name*) : il oriente vers la cause.

```powershell
Get-WinEvent -FilterHashtable @{LogName='Application'; Id=1000} -MaxEvents 10 | Format-List TimeCreated, Message
```

## Causes probables

| Module défaillant | Piste |
|---|---|
| `ntdll.dll`, `KERNELBASE.dll` | Générique : réparer/réinstaller l'application |
| DLL d'un complément (Outlook, Excel) | Complément tiers à désactiver |
| `clr.dll` / erreur .NET | Réparer le .NET Framework |
| DLL d'un pilote graphique | Mettre à jour le pilote, désactiver l'accélération matérielle |

## Résolution

1. Mettre à jour l'application.
2. Office : démarrer en mode sans échec (`outlook.exe /safe`, `excel.exe /safe`) et désactiver les compléments.
3. Réparer : **Paramètres** > **Applications** > l'application > **Modifier** / **Réparer**.
4. Réinitialiser le profil applicatif (dossier dans `%AppData%`) après sauvegarde.
5. Réinstaller.

## Vérification

Plus de nouvel événement 1000 pour cette application.

## Escalader si

Application métier : transmettre à l'éditeur le module défaillant, la version et les étapes de reproduction.
