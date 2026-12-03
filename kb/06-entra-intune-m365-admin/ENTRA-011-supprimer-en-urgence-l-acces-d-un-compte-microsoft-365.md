---
id: ENTRA-011
titre: "Supprimer en urgence l'accès d'un compte Microsoft 365"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Sécurité des identités"
niveau: N2
faq: false
mots_cles: [révoquer sessions, bloquer connexion, Revoke-MgUserSignInSession, compte compromis, départ conflictuel, jetons]
systemes: [Microsoft Entra ID]
references: ["Revoke-MgUserSignInSession", "Update-MgUser -AccountEnabled:$false"]
maj: 2026-12
---

## Symptômes

Compte compromis, appareil volé ou départ conflictuel : l'accès doit être coupé immédiatement, y compris sur les sessions déjà ouvertes (mobile, navigateur).

## Diagnostic

Le compte est-il **synchronisé depuis l'AD** ? Dans ce cas, le bloquer dans Entra seul sera annulé au prochain cycle : il faut aussi le désactiver dans l'AD.

## Résolution

```powershell
Connect-MgGraph -Scopes User.ReadWrite.All, User.RevokeSessions.All
Update-MgUser -UserId jdupont@entreprise.fr -AccountEnabled:$false   # compte cloud
Revoke-MgUserSignInSession -UserId jdupont@entreprise.fr             # invalide les jetons d'actualisation
```

Compte synchronisé : `Disable-ADAccount jdupont` puis `Start-ADSyncSyncCycle -PolicyType Delta` sur le serveur Entra Connect.

Compléter selon le contexte :
- réinitialiser le mot de passe deux fois ;
- supprimer les méthodes MFA ajoutées récemment ;
- Intune > appareil perdu/volé : **Réinitialisation** ou **Mise hors service** ;
- désactiver les règles de transfert créées par l'attaquant (SEC-002).

Les jetons d'accès déjà émis restent valides jusqu'à une heure ; l'**évaluation continue de l'accès** (CAE) réduit ce délai pour les services compatibles.

## Vérification

Les journaux de connexion montrent des refus (*Utilisateur désactivé*) pour toute nouvelle tentative.

## Escalader si

Compte à privilèges (administrateur) concerné : incident de sécurité majeur, alerter immédiatement le responsable sécurité.
