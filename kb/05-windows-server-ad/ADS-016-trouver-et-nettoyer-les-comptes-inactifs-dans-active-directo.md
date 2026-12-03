---
id: ADS-016
titre: "Trouver et nettoyer les comptes inactifs dans Active Directory"
categorie: "Windows Server et Active Directory > Objets"
niveau: N2
faq: false
mots_cles: [comptes inactifs, lastLogonTimestamp, Search-ADAccount, AccountInactive, ordinateurs obsolètes, nettoyage AD]
systemes: [Windows Server 2016+]
references: ["Search-ADAccount -AccountInactive"]
maj: 2026-12
---

## Symptômes

Audit de sécurité ou licences : de nombreux comptes utilisateurs et ordinateurs ne sont plus utilisés.

## Diagnostic

```powershell
# Utilisateurs sans connexion depuis 90 jours (lastLogonTimestamp, précision ~14 jours)
Search-ADAccount -AccountInactive -TimeSpan 90.00:00:00 -UsersOnly |
  Where-Object Enabled | Select Name, SamAccountName, LastLogonDate | Export-Csv inactifs.csv -NoType -Encoding UTF8

# Ordinateurs inactifs
Search-ADAccount -AccountInactive -TimeSpan 90.00:00:00 -ComputersOnly | Select Name, LastLogonDate
```

Comptes à exclure de la revue automatique : comptes de service, comptes d'urgence (*break glass*), comptes de salles.

## Résolution

1. Faire valider la liste par les RH / managers.
2. **Désactiver** et déplacer (pas de suppression immédiate) :

```powershell
Import-Csv inactifs_valides.csv | ForEach-Object {
  Disable-ADAccount $_.SamAccountName
  Set-ADUser $_.SamAccountName -Description "Désactivé inactivité $(Get-Date -f yyyy-MM-dd)"
  Get-ADUser $_.SamAccountName | Move-ADObject -TargetPath "OU=Desactives,DC=entreprise,DC=local"
}
```

3. Supprimer après la période de rétention (ex. 90 jours), la corbeille AD étant activée (ADS-008).
4. Automatiser la revue chaque mois (tâche planifiée + rapport envoyé au support).

## Vérification

Le rapport du mois suivant ne contient plus que des exceptions documentées.

## Escalader si

Comptes à privilèges inactifs : signaler au responsable sécurité.
