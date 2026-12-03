---
id: ADS-017
titre: "Déléguer la réinitialisation des mots de passe au support N1"
categorie: "Windows Server et Active Directory > Sécurité"
niveau: N2
faq: false
mots_cles: [délégation, réinitialisation mot de passe, support N1, Assistant Délégation de contrôle, moindre privilège, dsacls]
systemes: [Windows Server 2016+]
references: ["Assistant Délégation de contrôle (ADUC)", "dsacls"]
maj: 2026-12
---

## Symptômes

Les techniciens N1 utilisent un compte administrateur du domaine pour réinitialiser des mots de passe, ce qui est un risque majeur.

## Diagnostic

Lister les membres des groupes à privilèges : `Get-ADGroupMember "Admins du domaine"` (« Domain Admins » en anglais). Aucun compte de support N1 ne doit y figurer.

## Résolution

1. Créer un groupe `GG_Support_N1`.
2. Dans ADUC, clic droit sur l'OU des utilisateurs (pas sur la racine du domaine) > **Délégation de contrôle** > ajouter `GG_Support_N1` > cocher :
   - *Réinitialiser les mots de passe utilisateur et forcer leur changement à la prochaine ouverture de session* ;
   - éventuellement *Lire toutes les informations utilisateur*.
3. Ajouter le déverrouillage (attribut `lockoutTime`) :

```cmd
dsacls "OU=Utilisateurs,DC=entreprise,DC=local" /I:S /G "ENTREPRISE\GG_Support_N1:RPWP;lockoutTime;user"
```

4. Donner aux techniciens un compte dédié (ex. `n1.jdupont`) membre de ce groupe, distinct de leur compte bureautique.
5. Exclure les comptes à privilèges de cette OU (ils sont protégés par AdminSDHolder de toute façon).

## Vérification

Avec un compte N1, la réinitialisation fonctionne sur un utilisateur standard et échoue sur un compte administrateur.

## Escalader si

Besoin de délégations plus larges (création de comptes, groupes) : valider avec le responsable sécurité.
