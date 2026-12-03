---
id: ADS-008
titre: "Restaurer un objet supprimé avec la corbeille Active Directory"
categorie: "Windows Server et Active Directory > Objets"
niveau: N2
faq: false
mots_cles: [corbeille AD, objet supprimé, Restore-ADObject, utilisateur supprimé, Recycle Bin, isDeleted]
systemes: [Windows Server 2016+]
references: ["Enable-ADOptionalFeature 'Recycle Bin Feature'"]
maj: 2026-12
---

## Symptômes

Un utilisateur, un groupe ou une OU a été supprimé par erreur.

## Diagnostic

1. La corbeille AD est-elle activée ? `Get-ADOptionalFeature -Filter 'Name -like "Recycle*"' | Select EnabledScopes` (vide = non activée).
2. Retrouver l'objet :

```powershell
Get-ADObject -Filter 'isDeleted -eq $true -and Name -like "*Dupont*"' -IncludeDeletedObjects -Properties LastKnownParent, whenChanged
```

## Résolution

1. Restaurer l'objet (avec ses groupes, son SID et ses attributs) :

```powershell
Get-ADObject -Filter 'isDeleted -eq $true -and Name -like "*Dupont*"' -IncludeDeletedObjects | Restore-ADObject
```

2. Pour une **OU** supprimée avec son contenu : restaurer d'abord l'OU, puis les objets dont `LastKnownParent` pointe vers elle.
3. Ou via le **Centre d'administration Active Directory** > nœud *Deleted Objects* > clic droit > **Restaurer**.
4. Si la corbeille n'était pas activée : restauration autoritaire depuis une sauvegarde de l'état système (`ntdsutil`), plus lourde. **Activer la corbeille maintenant** (irréversible, sans impact) :

```powershell
Enable-ADOptionalFeature 'Recycle Bin Feature' -Scope ForestOrConfigurationSet -Target (Get-ADForest).Name
```

## Vérification

L'utilisateur ouvre sa session et retrouve ses accès (groupes conservés).

## Escalader si

Suppression massive ou objet introuvable dans la corbeille : restauration autoritaire par le N3.
