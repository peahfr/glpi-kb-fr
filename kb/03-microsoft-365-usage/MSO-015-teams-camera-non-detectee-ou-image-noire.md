---
id: MSO-015
titre: "Teams : caméra non détectée ou image noire"
categorie: "Microsoft 365 (utilisateurs) > Teams"
niveau: N1
faq: false
mots_cles: [caméra Teams, webcam non détectée, image noire, confidentialité caméra, cache caméra, pilote webcam]
systemes: [Microsoft Teams, Windows 10/11]
references: ["Paramètres > Confidentialité et sécurité > Caméra"]
maj: 2026-12
---

## Symptômes

« Aucune caméra disponible » dans Teams, ou image noire.

## Diagnostic

1. Le PC a-t-il un cache physique sur la webcam, ou une touche de fonction qui coupe la caméra (icône caméra barrée sur une touche F) ?
2. L'application **Caméra** de Windows affiche-t-elle une image ? Sinon, problème système, pas Teams.
3. Une autre application (Zoom, navigateur) utilise-t-elle déjà la caméra ?

## Résolution

1. Ouvrir le cache, appuyer sur la touche de coupure caméra.
2. **Paramètres** > **Confidentialité et sécurité** > **Caméra** : activer l'accès et « Autoriser les applications de bureau ».
3. Fermer les autres applications de visio.
4. Dans Teams : Paramètres > **Appareils** > choisir la bonne caméra (intégrée ou externe).
5. Gestionnaire de périphériques > **Caméras** : désinstaller le périphérique puis **Rechercher les modifications sur le matériel**, ou mettre à jour le pilote.

## Vérification

L'aperçu vidéo s'affiche dans Paramètres > Appareils de Teams.

## Escalader si

La caméra n'apparaît pas dans le Gestionnaire de périphériques : peut être désactivée dans le BIOS ou en panne.
