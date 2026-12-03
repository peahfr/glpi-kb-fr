---
id: AZ-009
titre: "Key Vault : accès refusé à un secret"
categorie: "Microsoft Azure > Identités et accès"
niveau: N2
faq: false
mots_cles: [Key Vault, Forbidden, accès refusé secret, Key Vault Secrets User, stratégie d'accès, RBAC Key Vault, pare-feu Key Vault, identité managée]
systemes: [Azure Key Vault]
references: ["az keyvault secret show", "Key Vault > Configuration d'accès"]
maj: 2026-12
---

## Symptômes

L'application ou le pipeline obtient `Forbidden` / `does not have secrets get permission on key vault`, ou `Client address is not authorized` lors de la lecture d'un secret.

## Diagnostic

1. **Modèle d'autorisation** du coffre (*Configuration d'accès*) : **RBAC Azure** (recommandé) ou **stratégies d'accès** (ancien modèle). Les deux ne se cumulent pas : en mode RBAC, les stratégies d'accès sont ignorées.
2. Quelle identité appelle ? (identité managée de l'App Service/VM/AKS, principal de service du pipeline.)
3. Message « Client address is not authorized » → **pare-feu** du Key Vault.

## Résolution

1. Mode RBAC : attribuer **Key Vault Secrets User** (lecture des secrets) à l'identité, au niveau du coffre (ou du secret) :

```bash
az role assignment create --assignee <objectId> --role "Key Vault Secrets User" \
  --scope $(az keyvault show -n kv-app-prod --query id -o tsv)
```

2. Mode stratégies d'accès : ajouter une stratégie avec la permission *Get/List* sur les secrets — ou mieux, migrer vers RBAC.
3. Réseau : autoriser le sous-réseau/IP ou utiliser un point de terminaison privé (AZ-010).
4. App Service : vérifier que l'identité managée est activée et que les références Key Vault (`@Microsoft.KeyVault(...)`) ont un statut *Résolu*.

## Vérification

`az keyvault secret show --vault-name kv-app-prod -n db-password` réussit avec l'identité concernée, et l'application démarre.

## Escalader si

Besoin du rôle *Key Vault Administrator* : réservé à l'équipe sécurité/plateforme.
