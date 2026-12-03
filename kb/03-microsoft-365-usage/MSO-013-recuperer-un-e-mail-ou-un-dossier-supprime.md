---
id: MSO-013
titre: "Récupérer un e-mail ou un dossier supprimé"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [mail supprimé, récupérer éléments supprimés, Éléments récupérables, dossier supprimé, corbeille Outlook]
systemes: [Exchange Online, Outlook]
references: ["Get-RecoverableItems", "Restore-RecoverableItems"]
maj: 2026-12
---

## Symptômes

L'utilisateur a supprimé un message ou un dossier entier par erreur, ou vidé les Éléments supprimés.

## Diagnostic

1. Depuis combien de temps ? Par défaut, les éléments restent récupérables **14 jours** après avoir vidé la corbeille (jusqu'à 30 jours si l'administrateur l'a configuré).
2. Le dossier **Éléments supprimés** contient-il encore l'élément ?

## Résolution

1. Dans **Éléments supprimés** : clic droit > **Déplacer** > Boîte de réception.
2. Sinon : dans Éléments supprimés, cliquer sur **Récupérer les éléments récemment supprimés de ce dossier** (Outlook classique) ou sur **Récupérer les éléments supprimés de ce dossier** (Outlook Web), sélectionner et **Restaurer**.
3. Pour un dossier entier supprimé : le dossier apparaît en général dans Éléments supprimés avec son contenu ; le déplacer à nouveau dans la boîte.
4. Côté admin (N2) si l'utilisateur ne retrouve rien :

```powershell
Get-RecoverableItems jdupont@entreprise.fr -SubjectContains "Facture" -FilterStartTime "2026-11-01"
Restore-RecoverableItems jdupont@entreprise.fr -SubjectContains "Facture" -FilterStartTime "2026-11-01"
```

## Vérification

Le message réapparaît dans la boîte de réception.

## Escalader si

Au-delà du délai de rétention : seule une sauvegarde tierce de Microsoft 365 (si elle existe) permet une restauration.
