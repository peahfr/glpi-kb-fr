---
id: IAC-009
titre: "HashiCorp Vault : coffre scellé (sealed) après un redémarrage"
categorie: "Infrastructure as Code > Gestion des secrets"
niveau: N3
faq: false
mots_cles: [HashiCorp Vault, sealed, unseal, Vault is sealed, auto-unseal, clés de descellement, OpenBao, Raft]
systemes: [HashiCorp Vault 1.x, OpenBao]
references: ["vault status", "vault operator unseal"]
maj: 2026-12
---

## Symptômes

Applications et pipelines incapables de lire leurs secrets : `Error making API request… Code: 503. Errors: * Vault is sealed`.

## Diagnostic

```bash
export VAULT_ADDR=https://vault.entreprise.local:8200
vault status          # Sealed: true ? Unseal Progress ? Type de descellement (shamir / awskms / azurekeyvault / transit)
```

Au démarrage, Vault est **scellé** : la clé maîtresse n'est pas en mémoire. Il faut le desceller manuellement (clés Shamir réparties entre plusieurs personnes) ou automatiquement (auto-unseal via un KMS cloud ou un HSM).

## Résolution

1. **Descellement manuel** : chaque détenteur saisit sa part jusqu'au seuil (ex. 3 sur 5), sur **chaque** nœud :

```bash
vault operator unseal          # répété par chaque détenteur de clé
```

2. **Auto-unseal en échec** : vérifier l'accès au KMS (identité managée/rôle IAM, réseau, clé désactivée) dans les journaux de Vault ; le coffre se descelle dès que le KMS est joignable.
3. Cluster Raft : vérifier ensuite `vault operator raft list-peers` (leader élu).
4. Pour éviter l'intervention humaine à chaque redémarrage : mettre en place l'**auto-unseal** (Azure Key Vault, AWS KMS, GCP KMS, HSM).

## Vérification

`vault status` affiche `Sealed: false` et les applications relisent leurs secrets.

## Escalader si

Parts de clés ou clés de récupération perdues : impossible de desceller ; procédure de reprise à préparer **avant** l'incident (détenteurs, coffre physique).
