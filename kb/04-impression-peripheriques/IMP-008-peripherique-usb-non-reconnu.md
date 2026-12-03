---
id: IMP-008
titre: "Périphérique USB non reconnu"
categorie: "Impression et périphériques > Périphériques USB"
niveau: N1
faq: false
mots_cles: [USB non reconnu, clé USB, périphérique inconnu, "Périphérique USB non reconnu", gestionnaire de périphériques, blocage USB]
systemes: [Windows 10/11]
references: ["devmgmt.msc"]
maj: 2026-12
---

## Symptômes

« Périphérique USB non reconnu » ou rien ne se passe quand la clé, le disque ou l'accessoire est branché.

## Diagnostic

1. Tester un autre port (éviter les hubs non alimentés) et un autre PC.
2. **Gestionnaire de périphériques** (`devmgmt.msc`) : périphérique avec un point d'exclamation ?
3. Clé USB visible dans **Gestion des disques** (`diskmgmt.msc`) mais sans lettre ?
4. Une stratégie de sécurité bloque-t-elle le stockage USB ? (Message « Accès refusé » ou blocage par l'EDR.)

## Résolution

1. Débrancher, redémarrer, rebrancher.
2. Gestionnaire de périphériques : clic droit > **Désinstaller le périphérique**, puis **Action** > **Rechercher les modifications sur le matériel**.
3. Désactiver la suspension sélective USB : Options d'alimentation > Modifier les paramètres du mode > Paramètres USB > désactivé.
4. Dans Gestion des disques, attribuer une lettre de lecteur à la clé.
5. Blocage par stratégie : ne pas contourner ; suivre la procédure d'exception si le besoin est validé.

## Vérification

Le périphérique apparaît dans l'Explorateur ou fonctionne normalement.

## Escalader si

Clé USB d'origine inconnue (trouvée, reçue par courrier) : ne pas la brancher, la remettre à la sécurité (SEC-009).
