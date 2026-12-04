---
id: MSO-020
titre: "Teams : messages en retard ou statut de présence incorrect"
categorie: "Microsoft 365 (utilisateurs) > Teams"
niveau: N1
faq: true
mots_cles: [Teams, statut, présence, messages en retard, absent, disponible, cache Teams]
systemes: [Microsoft Teams, Windows, macOS]
references: ["https://support.microsoft.com/teams"]
maj: 2026-12
---

## Symptômes

L'utilisateur apparaît « Absent » alors qu'il travaille, ou reçoit les messages avec plusieurs minutes de retard.

## Diagnostic

1. Teams passe automatiquement en « Absent » après une période d'inactivité sur le PC, ou quand l'ordinateur est verrouillé.
2. Le statut est synchronisé avec le calendrier Outlook (réunion = « Occupé »).
3. Retards de messages : connexion réseau instable, ou plusieurs appareils connectés en même temps.

## Résolution

1. Définir le statut manuellement en cliquant sur sa photo de profil (il reste en place pour la durée choisie).
2. Se déconnecter puis se reconnecter à Teams.
3. Vider le cache de Teams : quitter Teams, puis supprimer le contenu du dossier de cache (nouveau Teams : `%LOCALAPPDATA%\Packages\MSTeams_8wekyb3d8bbwe\LocalCache\Microsoft\MSTeams`), et relancer.
4. Vérifier la connexion réseau (Wi-Fi, VPN).

## Vérification

Le statut change correctement et les messages arrivent instantanément.

## Escalader si

Le problème touche tout un service : incident Microsoft 365 possible (centre d'administration › *Intégrité du service*).
