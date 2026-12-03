---
id: MSO-003
titre: "Boîte aux lettres pleine"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [boîte pleine, quota, "Votre boîte aux lettres est pleine", archivage, Éléments supprimés, taille boîte]
systemes: [Exchange Online, Outlook]
references: ["Get-EXOMailboxStatistics"]
maj: 2026-12
---

## Symptômes

« Votre boîte aux lettres est presque pleine » puis impossibilité d'envoyer, voire de recevoir des messages.

## Diagnostic

1. Taille actuelle : Outlook > Fichier > **Outils** > **Nettoyage de boîte aux lettres** > **Afficher la taille de la boîte aux lettres**.
2. Côté admin :

```powershell
Get-EXOMailboxStatistics jdupont@entreprise.fr | Select DisplayName, TotalItemSize, ItemCount
Get-EXOMailbox jdupont@entreprise.fr -Properties ProhibitSendQuota, ArchiveStatus | Select ProhibitSendQuota, ArchiveStatus
```

## Résolution

1. Avec l'utilisateur : vider **Éléments supprimés** et **Courrier indésirable**.
2. Trier par taille : dans la recherche, filtrer « Taille : Très grande (> 5 Mo) », supprimer ou enregistrer les pièces jointes sur OneDrive.
3. Vider le dossier **Éléments envoyés** ancien.
4. Activer l'**archive en ligne** (si la licence l'inclut) et une stratégie de rétention qui déplace les messages de plus de 2 ans : centre d'administration Exchange > boîte > **Autres** > **Boîte aux lettres d'archivage**.
5. Ne pas créer de fichiers PST locaux : ils ne sont pas sauvegardés.

## Vérification

La taille repasse sous l'avertissement, l'envoi fonctionne.

## Escalader si

La licence ne permet pas l'archive et le besoin est réel : demande de changement de licence.
