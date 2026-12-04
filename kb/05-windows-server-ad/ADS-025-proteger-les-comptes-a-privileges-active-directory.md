---
id: ADS-025
titre: "Protéger les comptes à privilèges Active Directory"
categorie: "Windows Server et Active Directory > Sécurité AD"
niveau: N3
faq: false
mots_cles: [comptes à privilèges, Admins du domaine, Protected Users, tiering, compte d'administration dédié, PingCastle]
systemes: [Active Directory, Windows Server]
references: ["https://cyber.gouv.fr/publications/recommandations-pour-ladministration-securisee-des-si-reposant-sur-ad", "https://learn.microsoft.com/windows-server/security/credentials-protection-and-management/protected-users-security-group"]
maj: 2026-12
---

## Symptômes

Un audit (PingCastle, Purple Knight, audit ANSSI) relève trop de membres dans les groupes d'administration, des comptes d'administration utilisés pour la messagerie, ou des mots de passe anciens.

## Diagnostic

```powershell
Get-ADGroupMember "Admins du domaine" -Recursive | Select-Object Name
Get-ADGroupMember "Administrateurs de l'entreprise" -Recursive | Select-Object Name
Get-ADUser -Filter {AdminCount -eq 1} -Properties PasswordLastSet, LastLogonDate | Select-Object Name, PasswordLastSet, LastLogonDate
```

## Résolution

1. **Comptes séparés** : chaque administrateur a un compte nominatif d'administration (`adm-jdupont`), sans messagerie ni navigation Internet.
2. **Réduire** les membres des groupes privilégiés au strict minimum ; utiliser la délégation fine pour le support (ADS-017).
3. Ajouter les comptes d'administration au groupe **Protected Users** (après test : il interdit NTLM, la délégation et la mise en cache des identifiants) et cocher « Le compte est sensible et ne peut pas être délégué ».
4. **Cloisonner** (modèle en tiers) : un compte Admin du domaine ne se connecte qu'aux DC et aux postes d'administration dédiés, jamais sur un poste utilisateur.
5. Mots de passe longs, renouvelés, et compte de secours (*break glass*) stocké dans un coffre (SEC-023).
6. Administrateurs locaux : LAPS (ADS-015).

## Vérification

Nouvel audit avec un score amélioré, liste des comptes privilégiés validée et revue chaque trimestre.

## Escalader si

Comptes de service membres des Admins du domaine : projet de réduction des droits avec les éditeurs concernés.
