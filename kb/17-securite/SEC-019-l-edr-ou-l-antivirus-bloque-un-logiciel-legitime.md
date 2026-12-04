---
id: SEC-019
titre: "L'EDR ou l'antivirus bloque un logiciel légitime"
categorie: "Sécurité et réponse à incident > Postes et EDR"
niveau: N2
faq: false
mots_cles: [EDR, antivirus, faux positif, exclusion, Defender for Endpoint, quarantaine, logiciel bloqué]
systemes: [Microsoft Defender for Endpoint, SentinelOne, CrowdStrike, Sophos, Windows]
references: ["https://learn.microsoft.com/defender-endpoint/defender-endpoint-false-positives-negatives"]
maj: 2026-12
---

## Symptômes

Un logiciel métier ne se lance plus, un script d'administration est supprimé, ou un fichier part en quarantaine après une mise à jour de l'EDR.

## Diagnostic

1. Console de l'EDR : retrouver l'alerte (poste, fichier, hash, règle déclenchée, action).
2. **Ne pas supposer le faux positif** : vérifier l'origine du fichier (éditeur, signature numérique, chemin d'installation), sa réputation (SEC-025) et le contexte (mise à jour légitime ou fichier téléchargé ?).
3. Plusieurs postes touchés en même temps après une mise à jour de signatures : faux positif probable.

## Résolution

1. Faux positif confirmé : le **déclarer** à l'éditeur de l'EDR (soumission depuis la console).
2. Créer l'exclusion la plus **étroite** possible : de préférence par certificat de l'éditeur ou par hash, plutôt que par dossier entier ; jamais d'exclusion de `C:\`, `C:\Users` ou d'un dossier temporaire.
3. Restaurer le fichier depuis la quarantaine.
4. Documenter l'exclusion (ticket, justification, date de revue).

## Vérification

Le logiciel fonctionne, l'alerte est classée « faux positif », et l'exclusion apparaît dans la liste revue périodiquement.

## Escalader si

Le fichier n'est pas signé, vient d'Internet ou a un comportement suspect : traiter comme un incident (SEC-005).
