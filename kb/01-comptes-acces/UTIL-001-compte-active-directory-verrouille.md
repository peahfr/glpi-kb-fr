---
id: UTIL-001
titre: "Compte Active Directory verrouillé"
categorie: "Comptes et accès > Active Directory"
niveau: N1
faq: false
mots_cles: [compte verrouillé, verrouillage, "Le compte référencé est actuellement verrouillé", lockout, AD]
systemes: [Windows Server 2016+, Windows 10/11]
references: ["Get-Help Unlock-ADAccount", "Get-Help Search-ADAccount"]
maj: 2026-12
---

## Symptômes

L'utilisateur ne peut plus ouvrir de session et voit : « Le compte référencé est actuellement verrouillé et vous ne pourrez peut-être pas vous y connecter ». Les accès Outlook, VPN ou Wi-Fi d'entreprise peuvent aussi échouer.

## Diagnostic

1. Vérifier l'identité de l'appelant selon la procédure interne (rappel sur le numéro connu, question de sécurité, manager).
2. Contrôler l'état du compte :

```powershell
Get-ADUser jdupont -Properties LockedOut, BadLogonCount, LastBadPasswordAttempt, PasswordExpired |
  Select Name, LockedOut, BadLogonCount, LastBadPasswordAttempt, PasswordExpired
```

3. Lister tous les comptes verrouillés : `Search-ADAccount -LockedOut | Select Name, SamAccountName`.

## Causes probables

- Plusieurs saisies erronées du mot de passe (Verr. Maj, clavier QWERTY).
- Ancien mot de passe encore enregistré sur un téléphone, un lecteur réseau ou une tâche planifiée (voir UTIL-002 si le verrouillage revient).

## Résolution

1. Déverrouiller : `Unlock-ADAccount -Identity jdupont`, ou dans « Utilisateurs et ordinateurs Active Directory » > propriétés du compte > onglet **Compte** > cocher **Déverrouiller le compte**.
2. Si le mot de passe est aussi oublié ou expiré, appliquer UTIL-003.
3. Demander à l'utilisateur d'ouvrir sa session immédiatement pendant l'appel.

## Vérification

`Get-ADUser jdupont -Properties LockedOut` renvoie `LockedOut : False` et l'utilisateur ouvre sa session.

## Escalader si

Le compte se reverrouille dans les minutes qui suivent : escalader en N2 avec l'heure du verrouillage (recherche de la source, UTIL-002).
