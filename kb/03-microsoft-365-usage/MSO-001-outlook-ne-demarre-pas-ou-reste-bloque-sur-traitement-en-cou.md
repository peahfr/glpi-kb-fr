---
id: MSO-001
titre: "Outlook ne démarre pas ou reste bloqué sur « Traitement en cours »"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [Outlook ne démarre pas, Traitement en cours, outlook.exe /safe, nouveau profil, compléments, Chargement du profil]
systemes: [Microsoft 365 Apps, Outlook classique]
references: ["outlook.exe /safe", "Panneau de configuration > Courrier (32 bits)"]
maj: 2026-12
---

## Symptômes

Outlook reste bloqué sur « Chargement du profil » ou « Traitement en cours », ou se ferme aussitôt ouvert.

## Diagnostic

1. Vérifier qu'aucun `OUTLOOK.EXE` ne tourne déjà en arrière-plan (Gestionnaire des tâches) : le terminer.
2. Tester en **mode sans échec** : `Win + R` > `outlook.exe /safe`. S'il démarre, un complément est en cause.
3. Tester Outlook sur le Web (https://outlook.office.com) : si la messagerie y fonctionne, le problème est local.

## Résolution

1. **Compléments** : Fichier > Options > Compléments > Gérer **Compléments COM** > Atteindre : décocher les compléments tiers, redémarrer, puis les réactiver un par un pour trouver le coupable.
2. **Nouveau profil** : Panneau de configuration > **Courrier** (Microsoft Outlook) > **Afficher les profils** > **Ajouter** ; configurer le compte, puis cocher « Toujours utiliser ce profil ». L'ancien profil peut être supprimé ensuite (le fichier OST sera recréé, le téléchargement peut prendre du temps).
3. **Réparer Office** : Paramètres > Applications > Microsoft 365 > Modifier > **Réparation rapide**, puis **Réparation en ligne** si nécessaire.
4. Nouvel Outlook : basculer temporairement vers l'autre version (bouton en haut à droite) le temps de corriger.

## Vérification

Outlook s'ouvre normalement et la boîte se synchronise (« Tous les dossiers sont à jour » en bas).

## Escalader si

Le problème touche tous les utilisateurs en même temps : vérifier l'état du service dans le centre d'administration Microsoft 365 (Intégrité du service).
