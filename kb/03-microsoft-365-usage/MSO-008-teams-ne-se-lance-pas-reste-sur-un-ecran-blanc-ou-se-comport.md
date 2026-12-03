---
id: MSO-008
titre: "Teams ne se lance pas, reste sur un écran blanc ou se comporte bizarrement"
categorie: "Microsoft 365 (utilisateurs) > Teams"
niveau: N1
faq: false
mots_cles: [Teams ne démarre pas, écran blanc, vider cache Teams, nouveau Teams, MSTeams, réinitialiser Teams]
systemes: [Microsoft Teams (nouveau), Windows 10/11]
references: ["%LOCALAPPDATA%\\Packages\\MSTeams_8wekyb3d8bbwe"]
maj: 2026-12
---

## Symptômes

Teams affiche un écran blanc, une boucle de connexion, des messages qui ne se chargent pas ou des notifications absentes.

## Diagnostic

1. Teams fonctionne-t-il sur le Web (https://teams.microsoft.com) ? Si oui, problème local.
2. Vérifier l'intégrité du service Microsoft 365 si plusieurs utilisateurs sont touchés.

## Résolution

1. Quitter Teams complètement : clic droit sur l'icône près de l'horloge > **Quitter**.
2. **Réinitialiser** l'application (nouveau Teams) : Paramètres Windows > **Applications** > **Applications installées** > Microsoft Teams > **Options avancées** > **Réinitialiser**.
3. Ou vider le cache manuellement, Teams fermé :

```powershell
Stop-Process -Name ms-teams -Force -ErrorAction SilentlyContinue
Remove-Item "$env:LOCALAPPDATA\Packages\MSTeams_8wekyb3d8bbwe\LocalCache\Microsoft\MSTeams\*" -Recurse -Force
```

4. Relancer Teams et se reconnecter.
5. En dernier recours : désinstaller puis réinstaller Teams.

## Vérification

Teams démarre, conversations et canaux se chargent, un message test est envoyé.

## Escalader si

Problème sur le Web aussi : compte ou licence (vérifier qu'une licence Teams est attribuée).
