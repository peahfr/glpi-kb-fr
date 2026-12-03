---
id: ENTRA-002
titre: "Un utilisateur est bloqué par l'accès conditionnel"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Accès conditionnel"
niveau: N2
faq: false
mots_cles: [accès conditionnel, conditional access, AADSTS53003, AADSTS50076, journaux de connexion, appareil non conforme, bloqué]
systemes: [Microsoft Entra ID]
references: ["Entra > Surveillance > Journaux de connexion", "Outil What If de l'accès conditionnel"]
maj: 2026-12
---

## Symptômes

« Vous ne pouvez pas accéder à ceci pour l'instant », code **AADSTS53003** (bloqué par l'accès conditionnel), **AADSTS53000** (appareil non conforme) ou demande MFA inattendue.

## Diagnostic

1. Entra > **Surveillance et intégrité** > **Journaux de connexion** > filtrer sur l'utilisateur > ouvrir l'échec.
2. Onglet **Accès conditionnel** : la stratégie qui a bloqué (*Échec*) et la condition non remplie (emplacement, appareil, application cliente, risque).
3. Onglet **Informations sur l'appareil** : joint ? conforme ? navigateur ?
4. Tester un scénario avec l'outil **What If** (Accès conditionnel > Stratégies > What If).

## Causes probables

- Connexion depuis un pays ou une IP non autorisée.
- Appareil personnel ou non conforme (ENTRA-004).
- Application ancienne utilisant l'authentification héritée.
- Risque utilisateur/connexion élevé (Identity Protection).

## Résolution

1. Appareil : rendre le poste conforme ou l'enregistrer (Portail d'entreprise).
2. Voyage : ajouter temporairement l'utilisateur à un groupe d'exclusion documenté, avec date de fin.
3. Risque : vérifier l'activité ; si légitime, **Confirmer comme sûr** dans Identity Protection et faire changer le mot de passe ; sinon, SEC-002.
4. Ne jamais désactiver une stratégie globale pour débloquer une personne.

## Vérification

Nouvelle tentative réussie, visible avec le statut *Réussite* dans les journaux de connexion.

## Escalader si

Stratégie mal conçue bloquant de nombreux utilisateurs : correction par le responsable de l'accès conditionnel, en mode *Rapport uniquement* d'abord.
