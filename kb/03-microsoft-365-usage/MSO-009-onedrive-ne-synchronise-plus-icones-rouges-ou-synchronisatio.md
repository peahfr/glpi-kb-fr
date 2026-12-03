---
id: MSO-009
titre: "OneDrive ne synchronise plus (icônes rouges ou synchronisation suspendue)"
categorie: "Microsoft 365 (utilisateurs) > OneDrive et SharePoint"
niveau: N1
faq: false
mots_cles: [OneDrive synchronisation, croix rouge, synchronisation en attente, onedrive.exe /reset, chemin trop long, caractères interdits]
systemes: [OneDrive, Windows 10/11]
references: ["%localappdata%\\Microsoft\\OneDrive\\onedrive.exe /reset"]
maj: 2026-12
---

## Symptômes

Croix rouges sur les fichiers, icône OneDrive avec un symbole d'erreur ou de pause, fichiers absents sur un autre appareil.

## Diagnostic

1. Cliquer sur l'icône nuage près de l'horloge : le message d'erreur précis s'affiche (fichier verrouillé, nom invalide, espace insuffisant…).
2. Vérifier le quota : https://onedrive.com > Paramètres > Stockage.
3. Vérifier l'espace disque local (POSTE-002).

## Causes probables

- Nom de fichier avec caractères interdits (`" * : < > ? / \ |`) ou commençant/finissant par un espace.
- Chemin complet trop long (plus de 400 caractères).
- Fichier ouvert et verrouillé (Excel, Access, PST).
- Type de fichier bloqué par stratégie (`.pst`, `.tmp`).

## Résolution

1. Corriger le nom ou raccourcir le chemin (déplacer les sous-dossiers profonds).
2. Fermer le fichier verrouillé, ou le sortir du dossier synchronisé (les PST n'ont rien à y faire).
3. Reprendre la synchronisation : icône OneDrive > Paramètres (engrenage) > **Reprendre la synchronisation**.
4. Réinitialiser OneDrive si rien ne bouge : `Win + R` >

```
%localappdata%\Microsoft\OneDrive\onedrive.exe /reset
```

   puis relancer OneDrive s'il ne redémarre pas seul (la resynchronisation complète peut prendre du temps, aucun fichier n'est supprimé).

## Vérification

L'icône indique « Vos fichiers sont synchronisés » et les fichiers sont visibles sur https://onedrive.com.

## Escalader si

Erreurs liées à une bibliothèque SharePoint (droits, bibliothèque supprimée) : escalader au propriétaire du site ou au N2.
