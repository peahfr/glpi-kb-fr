---
id: AZ-003
titre: "Azure : « AuthorizationFailed » (droits RBAC insuffisants)"
categorie: "Microsoft Azure > Identités et accès"
niveau: N2
faq: false
mots_cles: [AuthorizationFailed, RBAC Azure, rôle, Contributeur, attribution de rôle, scope, does not have authorization to perform action]
systemes: [Azure Resource Manager, Microsoft Entra ID]
references: ["az role assignment list", "Portail > Contrôle d'accès (IAM) > Vérifier l'accès"]
maj: 2026-12
---

## Symptômes

`The client 'x' with object id 'y' does not have authorization to perform action 'Microsoft.Compute/virtualMachines/write' over scope '…'`.

## Diagnostic

1. Qui agit ? Un utilisateur, un **principal de service** (pipeline), une **identité managée** (application) ?
2. Quelle action et quelle étendue (*scope*) exactes sont dans le message ?
3. Portail > ressource > **Contrôle d'accès (IAM)** > **Vérifier l'accès** pour l'identité.

```bash
az role assignment list --assignee <objectId|appId> --all -o table
```

4. Une **affectation de refus** ou un verrou de ressource (*lock*) bloque-t-il ?

## Résolution

1. Attribuer le rôle **le plus restreint** qui couvre l'action, à la **plus petite étendue** possible (groupe de ressources plutôt qu'abonnement) :

```bash
az role assignment create --assignee <objectId> --role "Virtual Machine Contributor" \
  --scope /subscriptions/<sub>/resourceGroups/rg-app-prod
```

2. Plan de données distinct du plan de contrôle : lire un blob ou un secret nécessite un rôle de données (*Storage Blob Data Reader*, *Key Vault Secrets User*), même pour un Propriétaire (AZ-008, AZ-009).
3. Propagation : attendre quelques minutes, puis se reconnecter (`az login`) pour rafraîchir le jeton.
4. Droits privilégiés temporaires : **Privileged Identity Management** (activation juste-à-temps).

## Vérification

L'action réussit ; *Vérifier l'accès* affiche le rôle attendu.

## Escalader si

Rôle Propriétaire ou Administrateur de l'accès utilisateur demandé : validation sécurité.
