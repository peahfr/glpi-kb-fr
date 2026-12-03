---
id: AZ-008
titre: "Compte de stockage Azure : erreur 403 « AuthorizationFailure »"
categorie: "Microsoft Azure > Stockage"
niveau: N2
faq: false
mots_cles: [Storage Account, 403, AuthorizationPermissionMismatch, AuthorizationFailure, pare-feu stockage, SAS expiré, Storage Blob Data Contributor]
systemes: [Azure Storage]
references: ["Compte de stockage > Mise en réseau", "az storage blob list --auth-mode login"]
maj: 2026-12
---

## Symptômes

Accès à des blobs ou fichiers refusé : `This request is not authorized to perform this operation` (AuthorizationFailure) ou `AuthorizationPermissionMismatch`.

## Diagnostic

1. **AuthorizationFailure** → généralement le **pare-feu réseau** du compte (accès public désactivé, IP non autorisée, pas de point de terminaison privé).
2. **AuthorizationPermissionMismatch** → identité authentifiée mais **sans rôle de données** (*Storage Blob Data Reader/Contributor*). Le rôle Propriétaire/Contributeur ne donne pas accès aux données.
3. Jeton SAS : expiré, permissions ou IP source incorrectes, clé de compte régénérée (SAS signé par l'ancienne clé invalide).
4. Accès par clé partagée désactivé (`allowSharedKeyAccess=false`) alors que l'application utilise la clé.

## Résolution

1. Réseau : autoriser l'IP ou le sous-réseau (*Mise en réseau* > Pare-feux et réseaux virtuels) ou passer par un **point de terminaison privé** (et son DNS : AZ-010). Exception « services Azure approuvés » si un service Azure doit y accéder.
2. Données : attribuer le rôle de données à l'identité, sur le conteneur ou le compte :

```bash
az role assignment create --assignee <objectId> --role "Storage Blob Data Contributor" \
  --scope /subscriptions/<sub>/resourceGroups/rg/providers/Microsoft.Storage/storageAccounts/stapp/blobServices/default/containers/exports
```

3. Remplacer les SAS et clés de compte par des **identités managées** (pas de secret à faire tourner).
4. Tester avec l'identité Entra : `az storage blob list --account-name stapp -c exports --auth-mode login`.

## Vérification

La lecture/écriture réussit depuis l'application, avec l'accès public désactivé si la politique l'exige.

## Escalader si

Besoin d'exposer publiquement des fichiers : passer par un CDN/Front Door et une revue sécurité.
