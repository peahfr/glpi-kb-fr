---
id: MSO-017
titre: "Un fichier ou un dossier partagé dans Teams a disparu"
categorie: "Microsoft 365 (utilisateurs) > OneDrive et SharePoint"
niveau: N1
faq: false
mots_cles: [fichier disparu, corbeille SharePoint, Teams fichiers, restaurer fichier, historique des versions, supprimé]
systemes: [SharePoint Online, Microsoft Teams, OneDrive]
references: ["Corbeille SharePoint (premier et second niveau)"]
maj: 2026-12
---

## Symptômes

« Mon fichier a disparu du canal Teams » ou « quelqu'un a écrasé mon document ».

## Diagnostic

1. Rechercher le fichier par son nom dans la barre de recherche de SharePoint (il a peut-être été déplacé).
2. Teams > canal > **Fichiers** > **Ouvrir dans SharePoint**, puis consulter la **Corbeille** du site.

## Résolution

1. **Fichier supprimé** : site SharePoint > **Corbeille** > sélectionner > **Restaurer** (conservé 93 jours au total, premier et second niveau confondus). Si absent, le propriétaire du site peut consulter la **Corbeille de second niveau** (lien en bas de la corbeille).
2. **Fichier écrasé ou modifié par erreur** : clic droit sur le fichier > **Historique des versions** > **Restaurer** la version voulue.
3. **Gros incident (nombreux fichiers)** : le propriétaire peut utiliser **Restaurer cette bibliothèque** (Paramètres de la bibliothèque) à une date antérieure, dans la limite de 30 jours.
4. Pour OneDrive : même principe depuis https://onedrive.com > Corbeille, ou **Paramètres** > **Restaurer votre OneDrive**.

## Vérification

Le fichier est revenu à son emplacement d'origine avec le bon contenu.

## Escalader si

Suppression massive inexpliquée (des centaines de fichiers) : suspecter un rançongiciel ou une synchronisation défaillante, prévenir immédiatement le N2/sécurité (SEC-003).
