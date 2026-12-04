---
id: POSTE-027
titre: "Les fichiers PDF ne s'ouvrent pas ou s'ouvrent avec le mauvais logiciel"
categorie: "Poste de travail Windows > Logiciels"
niveau: N1
faq: true
mots_cles: [PDF, ouvrir PDF, lecteur PDF, application par défaut, Adobe Acrobat Reader, Edge]
systemes: [Windows 10, Windows 11, Adobe Acrobat Reader, Microsoft Edge]
references: ["https://support.microsoft.com/windows"]
maj: 2026-12
---

## Symptômes

Double-cliquer sur un PDF ouvre le navigateur alors que l'utilisateur veut Acrobat Reader (ou l'inverse), ou affiche une erreur.

## Diagnostic

Windows associe chaque type de fichier à une **application par défaut**. Après une mise à jour ou une installation, l'association peut changer.

## Résolution

1. Clic droit sur un fichier PDF › *Ouvrir avec* › *Choisir une autre application* › sélectionner l'application voulue › cocher **Toujours** (ou *Toujours utiliser cette application*).
2. Ou : *Paramètres › Applications › Applications par défaut* › rechercher `.pdf`.
3. Le PDF reste vide ou affiche une erreur : le télécharger à nouveau (fichier incomplet), ou l'ouvrir avec l'autre logiciel pour comparer.
4. PDF reçu par e-mail qui ne s'ouvre pas : vérifier que ce n'est pas un faux PDF (extension `.pdf.exe`, `.html`) et le signaler (SEC-004).

## Vérification

Les PDF s'ouvrent directement avec l'application choisie.

## Escalader si

L'association revient toujours à l'ancienne valeur : elle est imposée par une stratégie de l'entreprise (N2).
