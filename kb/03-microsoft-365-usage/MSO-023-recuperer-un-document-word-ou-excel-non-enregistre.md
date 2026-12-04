---
id: MSO-023
titre: "Récupérer un document Word ou Excel non enregistré"
categorie: "Microsoft 365 (utilisateurs) > Office"
niveau: N1
faq: true
mots_cles: [document non enregistré, récupération automatique, AutoRecover, Word, Excel, plantage]
systemes: [Microsoft 365 Apps, Word, Excel]
references: ["https://support.microsoft.com/office"]
maj: 2026-12
---

## Symptômes

Word ou Excel s'est fermé brutalement (plantage, coupure, PC éteint) ou l'utilisateur a cliqué sur « Ne pas enregistrer ».

## Diagnostic

Office enregistre régulièrement une copie de récupération (par défaut toutes les 10 minutes) ; les fichiers stockés sur OneDrive ou SharePoint sont enregistrés en continu (*Enregistrement automatique*).

## Résolution

1. Relancer Word ou Excel : le volet **Récupération de document** propose les versions récupérées.
2. Sinon : *Fichier › Informations › Gérer le document* (ou *Gérer le classeur*) › **Récupérer les documents non enregistrés**.
3. Chercher dans le dossier de récupération : `%LOCALAPPDATA%\Microsoft\Office\UnsavedFiles`.
4. Pour l'avenir : enregistrer les documents dans OneDrive afin d'activer l'enregistrement automatique.

## Vérification

Le document récupéré s'ouvre ; l'enregistrer immédiatement à son emplacement définitif.

## Escalader si

Rien n'apparaît : la récupération n'est plus possible, sauf ancienne version sur un emplacement synchronisé.
