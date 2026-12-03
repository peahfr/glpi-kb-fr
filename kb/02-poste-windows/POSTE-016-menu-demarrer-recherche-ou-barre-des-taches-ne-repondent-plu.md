---
id: POSTE-016
titre: "Menu Démarrer, recherche ou barre des tâches ne répondent plus"
categorie: "Poste de travail Windows > Interface"
niveau: N1
faq: false
mots_cles: [menu démarrer, barre des tâches, explorer.exe, recherche Windows, ne répond pas, bloqué]
systemes: [Windows 10/11]
references: ["Gestionnaire des tâches > Explorateur Windows > Redémarrer"]
maj: 2026-12
---

## Symptômes

Clic sur Démarrer sans effet, recherche qui reste vide, barre des tâches figée ou icônes disparues.

## Diagnostic

1. Le reste du PC répond-il (applications ouvertes, souris) ?
2. Le problème est-il apparu après une mise à jour ?

## Résolution

1. **Redémarrer l'Explorateur** : `Ctrl + Maj + Échap` > onglet **Processus** > **Explorateur Windows** > **Redémarrer**.
2. Si l'Explorateur a disparu : Gestionnaire des tâches > **Exécuter une nouvelle tâche** > `explorer.exe`.
3. Redémarrer le PC.
4. Réenregistrer les composants du menu Démarrer (PowerShell **administrateur**) :

```powershell
Get-AppxPackage -AllUsers Microsoft.Windows.StartMenuExperienceHost |
  ForEach-Object { Add-AppxPackage -DisableDevelopmentMode -Register "$($_.InstallLocation)\AppXManifest.xml" }
```

5. Si le problème persiste : réparer le système (POSTE-011).

## Vérification

Le menu Démarrer s'ouvre et la recherche trouve les applications.

## Escalader si

Le problème n'existe que pour un utilisateur : profil probablement endommagé (POSTE-005).
