---
id: ADS-005
titre: "Identifier et transférer les rôles FSMO"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N2
faq: false
mots_cles: [FSMO, PDC émulateur, maître RID, maître d'infrastructure, maître de schéma, netdom, Move-ADDirectoryServerOperationMasterRole, saisie]
systemes: [Windows Server 2016+]
references: ["netdom query fsmo"]
maj: 2026-12
---

## Symptômes

Préparation d'un décommissionnement de DC, ou erreurs liées à un DC détenteur de rôle défaillant (création d'objets impossible car plus de RID, heure du domaine incorrecte…).

## Diagnostic

```cmd
netdom query fsmo
```

Cinq rôles : **Schéma** et **Attribution de noms de domaine** (forêt), **PDC émulateur**, **RID** et **Infrastructure** (domaine).

## Résolution

**Transfert** (le détenteur actuel est en ligne) :

```powershell
Move-ADDirectoryServerOperationMasterRole -Identity DC02 `
  -OperationMasterRole PDCEmulator, RIDMaster, InfrastructureMaster, SchemaMaster, DomainNamingMaster
```

**Saisie** (le détenteur est mort définitivement et ne reviendra **jamais**) : même commande avec `-Force`. Ensuite, nettoyer les métadonnées du DC mort (ADUC > Domain Controllers > supprimer l'objet, ce qui lance le nettoyage) et ne jamais rallumer l'ancien DC sur le réseau.

Après transfert du **PDC émulateur**, reconfigurer la source de temps externe sur le nouveau détenteur (ADS-007).

## Vérification

`netdom query fsmo` affiche le nouveau détenteur ; `dcdiag /test:knowsofroleholders` passe.

## Escalader si

Saisie du maître de schéma ou de RID dans une forêt multi-domaines : validation N3.
