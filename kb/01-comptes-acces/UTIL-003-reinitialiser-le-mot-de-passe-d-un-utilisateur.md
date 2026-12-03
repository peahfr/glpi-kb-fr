---
id: UTIL-003
titre: "Réinitialiser le mot de passe d'un utilisateur"
categorie: "Comptes et accès > Active Directory"
niveau: N1
faq: false
mots_cles: [mot de passe oublié, réinitialisation, reset password, mot de passe expiré, Set-ADAccountPassword]
systemes: [Windows Server 2016+]
references: ["Get-Help Set-ADAccountPassword"]
maj: 2026-12
---

## Symptômes

« Votre mot de passe a expiré et doit être modifié » ou « Nom d'utilisateur ou mot de passe incorrect » alors que l'utilisateur a oublié son mot de passe.

## Diagnostic

1. **Vérifier l'identité** de l'appelant selon la procédure interne. Ne jamais réinitialiser sur simple demande par e-mail ou par un tiers.
2. Vérifier que le compte est actif et non verrouillé :

```powershell
Get-ADUser jdupont -Properties Enabled, LockedOut, PasswordExpired, PasswordLastSet
```

## Résolution

1. Générer un mot de passe temporaire conforme à la politique (longueur, complexité).
2. Réinitialiser et forcer le changement à la prochaine connexion :

```powershell
Set-ADAccountPassword jdupont -Reset -NewPassword (Read-Host -AsSecureString "Mot de passe temporaire")
Set-ADUser jdupont -ChangePasswordAtLogon $true
Unlock-ADAccount jdupont
```

3. Communiquer le mot de passe temporaire par un canal distinct (téléphone, SMS au numéro connu), jamais par e-mail.
4. Si le compte est synchronisé avec Microsoft 365, attendre le cycle de synchronisation (≈ 30 min) ou demander au N2 de le forcer (`Start-ADSyncSyncCycle -PolicyType Delta`).
5. Prévenir l'utilisateur de mettre à jour le mot de passe sur son téléphone (messagerie, Wi-Fi) pour éviter un verrouillage (UTIL-002).

## Vérification

L'utilisateur ouvre sa session, est invité à choisir un nouveau mot de passe et accède à sa messagerie.

## Escalader si

Le poste est hors du réseau de l'entreprise (télétravail sans VPN) : voir UTIL-010.
