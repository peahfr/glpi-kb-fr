---
id: UTIL-013
titre: "L'utilisateur ne peut plus se connecter : compte désactivé ou expiré"
categorie: "Comptes et accès > Comptes Active Directory"
niveau: N1
faq: false
mots_cles: [compte désactivé, compte expiré, accountExpires, Active Directory, connexion impossible, intérimaire]
systemes: [Active Directory, Windows]
references: ["https://learn.microsoft.com/powershell/module/activedirectory/get-aduser"]
maj: 2026-12
---

## Symptômes

À l'ouverture de session : « Votre compte a été désactivé » ou « Votre compte a expiré ». Cas fréquent pour les stagiaires, intérimaires et prestataires.

## Diagnostic

```powershell
Get-ADUser jdupont -Properties Enabled, AccountExpirationDate, LockedOut, PasswordExpired |
  Select-Object Name, Enabled, AccountExpirationDate, LockedOut, PasswordExpired
```

- `Enabled : False` → compte désactivé (départ, sécurité, inactivité).
- `AccountExpirationDate` dans le passé → contrat arrivé à échéance dans l'annuaire.
- `LockedOut : True` → verrouillage, voir UTIL-001.

## Résolution

1. Vérifier **pourquoi** le compte a été désactivé (ticket de départ, désactivation de sécurité) : ne jamais réactiver sans validation du manager ou de la sécurité.
2. Après validation, prolonger ou supprimer la date d'expiration :

```powershell
Set-ADAccountExpiration jdupont -DateTime "2027-03-31"
Enable-ADAccount jdupont
```

3. Noter la nouvelle date de fin dans le ticket.

## Vérification

L'utilisateur ouvre sa session ; `Get-ADUser` affiche `Enabled : True` et la bonne date d'expiration.

## Escalader si

Le compte a été désactivé par l'équipe sécurité (compromission) : ne rien modifier, transférer le ticket (SEC-002).
