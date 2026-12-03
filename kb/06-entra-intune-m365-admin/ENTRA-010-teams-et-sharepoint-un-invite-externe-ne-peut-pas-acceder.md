---
id: ENTRA-010
titre: "Teams et SharePoint : un invité externe ne peut pas accéder"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Collaboration externe"
niveau: N2
faq: false
mots_cles: [invité, accès externe, partage externe, B2B, guest, lien de partage, SharePoint partage désactivé]
systemes: [Microsoft Teams, SharePoint Online, Microsoft Entra ID]
references: ["Entra > Identités externes > Paramètres de collaboration externe", "Centre d'administration SharePoint > Stratégies > Partage"]
maj: 2026-12
---

## Symptômes

L'invité reçoit « Vous n'avez pas accès », ne reçoit pas le code de vérification, ou le bouton « Ajouter un invité » est absent.

## Diagnostic

Vérifier les niveaux dans l'ordre, du plus large au plus fin (le plus restrictif l'emporte) :
1. **Entra** > Identités externes > **Paramètres de collaboration externe** : qui peut inviter ? domaines autorisés/bloqués ?
2. **Centre d'administration SharePoint** > Stratégies > **Partage** : niveau de l'organisation (Tout le monde / Invités nouveaux et existants / Invités existants / Organisation uniquement).
3. Niveau du **site** concerné (peut être plus restrictif).
4. **Teams** : Centre d'administration Teams > Utilisateurs > **Accès invité** activé ? Paramètres de l'équipe.
5. Accès conditionnel appliqué aux invités (MFA exigé, conditions d'utilisation).

## Résolution

1. Aligner les paramètres selon la politique validée (ex. invités autorisés, domaines concurrents bloqués).
2. Inviter depuis Teams (Ajouter un membre > adresse externe) ou depuis Entra (Nouvel utilisateur > **Inviter un utilisateur externe**).
3. Invité qui ne reçoit pas le code : vérifier ses indésirables ; il peut aussi utiliser son compte Microsoft ou Google si la fédération est activée.
4. Mettre en place des **revues d'accès** périodiques pour retirer les invités inutiles.

## Vérification

L'invité ouvre l'équipe ou le document partagé.

## Escalader si

Demande de partage vers un domaine bloqué : validation du responsable sécurité.
