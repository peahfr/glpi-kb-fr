---
id: POSTE-002
titre: "Disque C: plein"
categorie: "Poste de travail Windows > Performances"
niveau: N1
faq: false
mots_cles: [disque plein, espace disque insuffisant, C plein, nettoyage de disque, cleanmgr, WinSxS]
systemes: [Windows 10/11]
references: ["cleanmgr /sageset", "Paramètres > Système > Stockage"]
maj: 2026-12
---

## Symptômes

« Espace disque insuffisant », barre de `C:` rouge dans l'Explorateur, mises à jour qui échouent, Outlook qui ne synchronise plus.

## Diagnostic

1. Vérifier l'espace : `Get-PSDrive C`.
2. **Paramètres** > **Système** > **Stockage** : voir les catégories qui occupent le plus.
3. Pour une analyse fine : `dir C:\Users\<user> /s` ou un outil type WinDirStat/WizTree s'il est autorisé.

## Causes probables

- Dossier **Téléchargements** volumineux, fichiers vidéo sur le bureau.
- Fichier OST Outlook très gros (MSO-004), cache Teams.
- Fichiers de mises à jour Windows, ancienne installation `Windows.old`.
- Fichiers OneDrive configurés en « toujours conserver sur cet appareil ».

## Résolution

1. **Nettoyage de disque** en mode administrateur : `cleanmgr` > **Nettoyer les fichiers système** > cocher *Nettoyage de Windows Update*, *Fichiers temporaires*, *Installations précédentes de Windows*.
2. Vider `%TEMP%` : `Win + R` > `%temp%` > tout supprimer (ignorer les fichiers en cours d'utilisation).
3. Avec l'utilisateur : trier **Téléchargements**, vider la corbeille.
4. OneDrive : clic droit sur les dossiers volumineux > **Libérer de l'espace** (les fichiers restent dans le cloud).
5. Réduire le cache des composants (admin) : `Dism /Online /Cleanup-Image /StartComponentCleanup`.

## Vérification

Au moins 15-20 % d'espace libre sur `C:`.

## Escalader si

Disque trop petit pour l'usage normal (SSD de 128 Go) : demande de remplacement matériel.
