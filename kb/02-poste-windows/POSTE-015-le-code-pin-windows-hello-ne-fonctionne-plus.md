---
id: POSTE-015
titre: "Le code PIN Windows Hello ne fonctionne plus"
categorie: "Poste de travail Windows > Authentification"
niveau: N1
faq: false
mots_cles: [Windows Hello, code PIN, "Un problème est survenu et votre code PIN n'est pas disponible", NGC, reconnaissance faciale]
systemes: [Windows 10/11]
references: ["C:\\Windows\\ServiceProfiles\\LocalService\\AppData\\Local\\Microsoft\\Ngc"]
maj: 2026-12
---

## Symptômes

« Un problème est survenu et votre code PIN n'est pas disponible », ou la reconnaissance faciale/empreinte ne fonctionne plus.

## Diagnostic

1. L'utilisateur connaît-il son mot de passe ? Cliquer sur **Options de connexion** sous le champ PIN pour utiliser le mot de passe.
2. Le PC est-il connecté au réseau (certains déploiements Hello for Business ont besoin du réseau à la première configuration) ?

## Résolution

1. Se connecter avec le mot de passe.
2. **Paramètres** > **Comptes** > **Options de connexion** > **Code PIN (Windows Hello)** > **J'ai oublié mon code PIN**, puis suivre l'assistant (MFA demandé).
3. Si l'option échoue : réinitialiser le conteneur Windows Hello (invite **administrateur**), puis redémarrer et recréer le PIN :

```cmd
takeown /f C:\Windows\ServiceProfiles\LocalService\AppData\Local\Microsoft\Ngc /r /d y
icacls C:\Windows\ServiceProfiles\LocalService\AppData\Local\Microsoft\Ngc /grant administrateurs:F /t
rd /s /q C:\Windows\ServiceProfiles\LocalService\AppData\Local\Microsoft\Ngc
```

   (Sur un Windows en anglais, remplacer `administrateurs` par `administrators`.) Tous les PIN du PC sont supprimés.

## Vérification

L'utilisateur se connecte avec son nouveau PIN après un redémarrage.

## Escalader si

La création du PIN échoue avec un code d'erreur sur un poste Hello for Business : escalader en N2 (Intune / Entra, ENTRA-004).
