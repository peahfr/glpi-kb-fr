---
id: MSO-010
titre: "Fichier « verrouillé pour modification par un autre utilisateur »"
categorie: "Microsoft 365 (utilisateurs) > OneDrive et SharePoint"
niveau: N1
faq: false
mots_cles: [fichier verrouillé, en cours d'utilisation, "verrouillé pour modification", lecture seule, Excel partagé, ~$ fichier]
systemes: [Microsoft 365 Apps, partage réseau, SharePoint]
references: ["Gestion de l'ordinateur > Dossiers partagés > Fichiers ouverts"]
maj: 2026-12
---

## Symptômes

« Ce fichier est verrouillé pour modification par [nom] » ou ouverture en lecture seule, alors que la personne citée affirme ne plus l'avoir ouvert.

## Diagnostic

1. Le fichier est-il sur un **partage réseau** ou sur **SharePoint/OneDrive/Teams** ?
2. La personne indiquée a-t-elle le fichier ouvert, éventuellement sur un autre PC ou une session RDP ?

## Résolution

**Sur SharePoint / Teams / OneDrive** (recommandé) :
1. Ouvrir le fichier dans l'application de bureau depuis SharePoint : la **co-édition** permet à plusieurs personnes de travailler en même temps.
2. Si le verrou persiste plus de 10 minutes après fermeture chez l'autre utilisateur, ouvrir le fichier dans le navigateur, ou attendre l'expiration du verrou.

**Sur un partage réseau** :
1. Demander à l'utilisateur cité de fermer Excel/Word (vérifier dans le Gestionnaire des tâches qu'aucun processus ne reste).
2. Supprimer le fichier propriétaire caché `~$NomDuFichier.xlsx` du dossier, s'il est orphelin.
3. Admin (N2) : sur le serveur, **Gestion de l'ordinateur** > **Dossiers partagés** > **Fichiers ouverts** > clic droit sur le fichier > **Fermer le fichier ouvert** (ou `Get-SmbOpenFile | Where-Object Path -like "*Budget*" | Close-SmbOpenFile`).

## Vérification

Le fichier s'ouvre en modification.

## Escalader si

Le phénomène est fréquent sur un partage : proposer la migration du dossier vers SharePoint/Teams.
