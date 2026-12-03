---
id: ADS-006
titre: "Kerberos : erreurs de SPN dupliqué ou KRB_AP_ERR_MODIFIED"
categorie: "Windows Server et Active Directory > Authentification"
niveau: N3
faq: false
mots_cles: [Kerberos, SPN, setspn, KRB_AP_ERR_MODIFIED, SPN dupliqué, événement 4, klist, authentification NTLM]
systemes: [Windows Server 2016+]
references: ["setspn -X", "klist purge"]
maj: 2026-12
---

## Symptômes

Accès à une application web intégrée (IIS, SQL Server, partage par alias DNS) avec demande d'identifiants inattendue ; événement **4** (*Security-Kerberos*, KRB_AP_ERR_MODIFIED) dans le journal Système.

## Diagnostic

```cmd
setspn -X                         :: recherche les SPN en double dans la forêt
setspn -Q HTTP/intranet.entreprise.local
klist                             :: tickets du client
```

## Causes probables

- Même SPN déclaré sur deux comptes (ancien serveur et nouveau, ou compte ordinateur et compte de service).
- Accès par un **alias DNS (CNAME)** sans SPN correspondant.
- Pool d'applications IIS exécuté sous un compte de service sans SPN.

## Résolution

1. Supprimer le doublon : `setspn -D HTTP/intranet.entreprise.local ANCIEN-SRV`.
2. Déclarer le SPN sur le bon compte : `setspn -S HTTP/intranet.entreprise.local DOMAINE\svc_intranet` (le `-S` vérifie les doublons avant d'ajouter).
3. Pour SQL Server : `MSSQLSvc/srv-sql.entreprise.local:1433` sur le compte de service SQL.
4. Purger les tickets sur le client : `klist purge`, puis tester.

## Vérification

`klist` montre un ticket pour le SPN du service et l'accès se fait sans demande d'identifiants.

## Escalader si

Délégation contrainte nécessaire (double saut, ex. IIS vers SQL) : conception à valider.
