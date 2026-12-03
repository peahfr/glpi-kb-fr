---
id: ADS-009
titre: "Impossible de joindre un poste au domaine"
categorie: "Windows Server et Active Directory > Objets"
niveau: N2
faq: false
mots_cles: [joindre domaine, Add-Computer, "Le domaine spécifié n'existe pas", contrôleur de domaine introuvable, quota 10 machines, compte ordinateur existe]
systemes: [Windows 10/11, Windows Server]
references: ["nltest /dsgetdc:entreprise.local", "Add-Computer"]
maj: 2026-12
---

## Symptômes

« Un contrôleur de domaine pour le domaine n'a pas pu être contacté », « Le compte existe déjà », « Vous avez dépassé le nombre maximal de comptes d'ordinateur ».

## Diagnostic

```cmd
ipconfig /all                       :: le DNS doit être un DC
nltest /dsgetdc:entreprise.local    :: localise un DC
nslookup -type=SRV _ldap._tcp.dc._msdcs.entreprise.local
```

## Causes probables

- Poste configuré avec un DNS public ou celui de la box.
- Compte ordinateur déjà existant (réinstallation avec le même nom).
- Utilisateur standard ayant déjà joint 10 machines (`ms-DS-MachineAccountQuota`).
- Flux bloqués (DNS 53, Kerberos 88, LDAP 389, SMB 445, RPC).

## Résolution

1. Corriger le DNS du poste vers les DC.
2. Préparer le compte ordinateur dans la bonne OU (ou le réinitialiser s'il existe) : ADUC > clic droit > **Réinitialiser le compte**.
3. Utiliser un compte de jonction délégué (droit « Créer/supprimer des objets ordinateur » sur l'OU) plutôt qu'un admin du domaine ; idéalement passer `ms-DS-MachineAccountQuota` à 0.
4. Joindre :

```powershell
Add-Computer -DomainName entreprise.local -OUPath "OU=Postes,DC=entreprise,DC=local" -Credential DOMAINE\svc_join -Restart
```

## Vérification

Après redémarrage, un compte du domaine ouvre une session.

## Escalader si

Erreurs RPC ou Kerberos entre le réseau du poste et les DC : flux à ouvrir (NET-013).
