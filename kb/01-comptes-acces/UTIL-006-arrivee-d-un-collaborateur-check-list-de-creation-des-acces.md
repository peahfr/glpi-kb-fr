---
id: UTIL-006
titre: "Arrivée d'un collaborateur : check-list de création des accès"
categorie: "Comptes et accès > Cycle de vie des comptes"
niveau: N1
faq: false
mots_cles: [nouvel arrivant, onboarding, création compte, check-list, New-ADUser, licence Microsoft 365]
systemes: [Active Directory, Microsoft 365]
references: ["Get-Help New-ADUser"]
maj: 2026-12
---

## Symptômes

Ticket de demande d'arrivée : un nouveau collaborateur doit disposer de ses accès le jour J.

## Diagnostic

1. Vérifier que la demande vient des RH ou du manager et contient : nom, prénom, service, fonction, date d'arrivée, manager, modèle de droits (« comme Mme X »), matériel.
2. Vérifier qu'aucun compte homonyme n'existe : `Get-ADUser -Filter "Surname -eq 'Dupont'"`.

## Résolution

1. **Compte AD** dans la bonne OU (les GPO en dépendent) :

```powershell
New-ADUser -Name "Jean Dupont" -GivenName Jean -Surname Dupont -SamAccountName jdupont `
  -UserPrincipalName jdupont@entreprise.fr -Path "OU=Comptabilite,OU=Utilisateurs,DC=entreprise,DC=local" `
  -Department "Comptabilité" -Title "Comptable" -Manager mmartin `
  -AccountPassword (Read-Host -AsSecureString) -ChangePasswordAtLogon $true -Enabled $true
```

2. **Groupes** : copier ceux du modèle validé par le manager (pas « tous les groupes de son collègue » sans validation).
3. **Microsoft 365** : après synchronisation, attribuer la licence (idéalement via un groupe de licences) et vérifier le pays d'utilisation.
4. **Matériel** : préparer le poste (Autopilot / masterisation), le téléphone, le badge.
5. **Applications métier** : ouvrir les demandes auprès des référents.
6. Préparer le document d'accueil : identifiant, procédure MFA (UTIL-005), lien du portail de changement de mot de passe, contact du support.

## Vérification

Le jour J, l'utilisateur ouvre sa session, enregistre son MFA et accède à sa messagerie et à ses dossiers.

## Escalader si

Droits inhabituels demandés (administrateur, accès financiers ou RH) sans validation écrite : bloquer et demander validation au responsable sécurité.
