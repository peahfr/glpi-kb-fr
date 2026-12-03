---
id: POSTE-003
titre: "Windows Update échoue ou reste bloqué"
categorie: "Poste de travail Windows > Mises à jour"
niveau: N2
faq: false
mots_cles: [Windows Update, échec mise à jour, 0x80070002, 0x800f0922, 0x8024, SoftwareDistribution, bloqué à 0%]
systemes: [Windows 10/11]
references: ["Get-WindowsUpdateLog", "DISM /RestoreHealth"]
maj: 2026-12
---

## Symptômes

Les mises à jour échouent avec un code (0x80070002, 0x800f0922, 0x8024xxxx…), restent bloquées à 0 % ou se réinstallent à chaque redémarrage.

## Diagnostic

1. Noter le code et la KB concernés : **Paramètres** > **Windows Update** > **Historique des mises à jour**.
2. Vérifier l'espace disque (POSTE-002) : au moins 10 Go libres.
3. Vérifier si le poste est piloté par WSUS ou Intune (GPO / stratégie) : `reg query HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate`.
4. Journal détaillé : `Get-WindowsUpdateLog` (génère un fichier sur le bureau).

## Causes probables

- Cache Windows Update corrompu.
- Fichiers système endommagés.
- Espace insuffisant, ou partition de récupération trop petite (0x800f0922 sur certaines KB).

## Résolution

1. Réparer l'image système (POSTE-011) : `DISM /Online /Cleanup-Image /RestoreHealth` puis `sfc /scannow`.
2. Réinitialiser les composants Windows Update (invite de commandes **administrateur**) :

```cmd
net stop wuauserv & net stop bits & net stop cryptsvc
ren C:\Windows\SoftwareDistribution SoftwareDistribution.old
ren C:\Windows\System32\catroot2 catroot2.old
net start cryptsvc & net start bits & net start wuauserv
```

3. Redémarrer, relancer la recherche de mises à jour.
4. En dernier recours, télécharger la KB depuis le **Catalogue Microsoft Update** et l'installer manuellement.

## Vérification

L'historique indique « Installée avec succès » et aucune mise à jour n'est en attente.

## Escalader si

Échec sur plusieurs postes avec le même code : problème de serveur WSUS ou de stratégie (ADS-014).
