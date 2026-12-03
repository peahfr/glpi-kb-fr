---
id: ENTRA-003
titre: "L'attribution d'une licence Microsoft 365 échoue"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Licences"
niveau: N2
faq: false
mots_cles: [licence, attribution licence échoue, emplacement d'utilisation, usageLocation, licences insuffisantes, licences par groupe, conflit de plans]
systemes: [Microsoft Entra ID, Microsoft 365]
references: ["Update-MgUser -UsageLocation", "Entra > Licences > Problèmes d'attribution"]
maj: 2026-12
---

## Symptômes

« Impossible d'attribuer la licence », ou utilisateur affiché en erreur dans un groupe de licences.

## Diagnostic

1. Entra > **Facturation** > **Licences** > le produit > **Utilisateurs sous licence** ou onglet **Problèmes de licence** du groupe.
2. Messages courants : *Emplacement d'utilisation manquant*, *Nombre de licences insuffisant*, *Plans de service mutuellement exclusifs*, *Proxy address déjà utilisée*.

## Résolution

1. **Emplacement d'utilisation** (obligatoire avant toute licence) :

```powershell
Connect-MgGraph -Scopes User.ReadWrite.All
Update-MgUser -UserId jdupont@entreprise.fr -UsageLocation FR
```

   Pour les comptes synchronisés, renseigner l'attribut `c` (pays) dans l'AD ou fixer l'emplacement par défaut du locataire.
2. **Licences insuffisantes** : libérer des licences (comptes désactivés : UTIL-007) ou en acheter.
3. **Conflit de plans** : désactiver le plan en double dans l'une des licences (ex. Exchange Online Plan 1 et Plan 2).
4. Groupes de licences : après correction, **Retraiter** le groupe.

## Vérification

L'utilisateur apparaît avec la licence active, sans erreur.

## Escalader si

Besoin de licences supplémentaires : validation budgétaire.
