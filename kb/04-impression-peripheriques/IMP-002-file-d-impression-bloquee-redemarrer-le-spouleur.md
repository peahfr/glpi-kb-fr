---
id: IMP-002
titre: "File d'impression bloquée : redémarrer le spouleur"
categorie: "Impression et périphériques > Imprimantes"
niveau: N1
faq: false
mots_cles: [file d'attente bloquée, spouleur, spooler, document bloqué, suppression impossible, PRINTERS]
systemes: [Windows 10/11, Windows Server]
references: ["C:\\Windows\\System32\\spool\\PRINTERS"]
maj: 2026-12
---

## Symptômes

Un document reste « En cours de suppression » ou « Erreur » dans la file d'attente et bloque toutes les impressions suivantes.

## Diagnostic

Ouvrir la file d'attente (Paramètres > Bluetooth et appareils > Imprimantes > l'imprimante > **Ouvrir la file d'attente**) et tenter **Annuler tous les documents**. Si rien ne bouge, vider le spouleur.

## Résolution

En invite de commandes **administrateur** :

```cmd
net stop spooler
del /q /f /s %systemroot%\System32\spool\PRINTERS\*
net start spooler
```

Ou en PowerShell :

```powershell
Stop-Service Spooler -Force
Remove-Item "$env:SystemRoot\System32\spool\PRINTERS\*" -Force
Start-Service Spooler
```

Sur un **serveur d'impression**, cette opération supprime les travaux de **tous** les utilisateurs : prévenir avant, ou supprimer seulement le travail bloqué (`Get-PrintJob -PrinterName "COPIEUR-RDC" | Remove-PrintJob`).

## Vérification

La file est vide et une page de test sort.

## Escalader si

Le spouleur s'arrête tout seul juste après le redémarrage : pilote défectueux, escalader en N2 (réinstallation du pilote, isolation du pilote).
