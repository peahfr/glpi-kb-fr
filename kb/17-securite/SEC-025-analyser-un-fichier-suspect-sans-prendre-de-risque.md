---
id: SEC-025
titre: "Analyser un fichier suspect sans prendre de risque"
categorie: "Sécurité et réponse à incident > Analyse"
niveau: N2
faq: false
mots_cles: [fichier suspect, hash, Get-FileHash, VirusTotal, bac à sable, sandbox, pièce jointe]
systemes: [Windows, Linux]
references: ["https://learn.microsoft.com/windows/security/application-security/application-isolation/windows-sandbox/windows-sandbox-overview"]
maj: 2026-12
---

## Symptômes

Un utilisateur signale une pièce jointe ou un fichier téléchargé suspect, et il faut savoir s'il est malveillant.

## Diagnostic

1. **Ne pas ouvrir** le fichier sur un poste de production.
2. Calculer son empreinte :

```powershell
Get-FileHash .\facture.docm -Algorithm SHA256
```

3. Rechercher l'empreinte (et non le fichier) sur un service de réputation comme VirusTotal : une empreinte connue donne souvent la réponse sans rien transmettre.
4. Examiner les métadonnées : extension réelle (`.pdf.exe`, `.iso`, `.lnk`, `.html`), signature numérique, expéditeur.

## Résolution

1. Empreinte connue comme malveillante : bloquer (SEC-022), rechercher le fichier sur les autres postes et dans les boîtes mail.
2. Empreinte inconnue : analyse dans un **bac à sable** isolé (Windows Sandbox, machine virtuelle sans réseau ou outil d'analyse dédié).
3. **Ne pas téléverser** sur un service public un document qui pourrait contenir des données confidentielles : les fichiers soumis y sont accessibles à d'autres utilisateurs du service.
4. Conserver une copie de l'échantillon dans une archive protégée par mot de passe pour l'analyse.

## Vérification

Une conclusion (malveillant, légitime, indéterminé) est inscrite au ticket avec l'empreinte et la méthode utilisée.

## Escalader si

Le fichier a été ouvert sur un poste : traiter le poste comme potentiellement compromis (SEC-005).
