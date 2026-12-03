---
id: IMP-005
titre: "Le scan vers dossier réseau ne fonctionne plus"
categorie: "Impression et périphériques > Numérisation"
niveau: N2
faq: false
mots_cles: [scan vers dossier, scan to folder, SMB, SMBv1, copieur numérisation, mot de passe scan, partage scan]
systemes: [Copieurs multifonctions, Windows Server, Windows 10/11]
references: ["Get-SmbServerConfiguration"]
maj: 2026-12
---

## Symptômes

Le copieur affiche « Erreur d'envoi », « Échec de connexion au serveur » ou « Erreur d'authentification » lors d'une numérisation vers un dossier partagé.

## Diagnostic

1. Qu'est-ce qui a changé ? Mot de passe du compte de scan, mise à jour Windows, nouveau serveur, renommage ?
2. Le chemin configuré sur le copieur est-il encore valide (`\\serveur\scans`) ? Tester depuis un PC.
3. Le copieur ne gère-t-il que **SMBv1** (copieurs anciens) ? Windows récent le désactive.
4. Vérifier la journalisation du serveur (événements 4625 pour un échec d'authentification).

## Causes probables

- Mot de passe du compte utilisé par le copieur expiré ou changé.
- Copieur limité à SMBv1 ou sans prise en charge de la signature SMB exigée par le serveur.
- Pare-feu du poste cible (scan vers un dossier sur un PC).

## Résolution

1. Utiliser un **compte de service dédié** au scan (mot de passe n'expirant pas, droits limités au dossier) et le mettre à jour dans le carnet d'adresses du copieur.
2. Mettre à jour le **firmware** du copieur pour activer SMBv2/v3. Ne pas réactiver SMBv1 sur le serveur.
3. Utiliser le **nom DNS complet** ou l'adresse IP du serveur dans le chemin.
4. Alternative : scan vers e-mail (IMP-006) ou vers SharePoint/OneDrive si le copieur le permet.

## Vérification

Un scan test arrive dans le dossier.

## Escalader si

Le copieur ne prend en charge que SMBv1 : demander une mise à niveau au prestataire du copieur.
