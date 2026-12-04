---
id: IMP-012
titre: "L'impression est très lente à démarrer ou à sortir"
categorie: "Impression et périphériques > Imprimantes"
niveau: N2
faq: false
mots_cles: [impression lente, spouleur, pilote, PDF lourd, serveur d'impression, file d'attente]
systemes: [Windows, serveur d'impression, imprimantes réseau]
references: ["https://learn.microsoft.com/troubleshoot/windows-server/printing/"]
maj: 2026-12
---

## Symptômes

Plusieurs minutes s'écoulent entre le clic sur « Imprimer » et la sortie de la page, ou les gros documents s'impriment très lentement.

## Diagnostic

1. Le problème touche-t-il un seul utilisateur, un seul document, ou tous ?
2. Document lourd (PDF avec images haute définition, plan) : comparer avec un document texte simple.
3. Passage par un serveur d'impression : file d'attente chargée ?
4. Type de pilote : un pilote universel générique peut être lent sur certains documents.

## Résolution

1. Document lourd : imprimer en option « Imprimer en tant qu'image » dans Acrobat, ou réduire la qualité.
2. Vider la file bloquée (IMP-002).
3. Installer le pilote spécifique recommandé par le constructeur (ou le pilote PCL plutôt que PostScript, selon le cas).
4. Serveur d'impression : vérifier la charge, l'espace disque du dossier du spouleur et les journaux *PrintService*.
5. Vérifier le réseau de l'imprimante (lien à 10 Mb/s, erreurs de port : NET-033).

## Vérification

Un document test sort en quelques secondes.

## Escalader si

Lenteur générale sur un serveur d'impression : analyse de charge et migration éventuelle vers Universal Print ou une solution d'impression cloud.
