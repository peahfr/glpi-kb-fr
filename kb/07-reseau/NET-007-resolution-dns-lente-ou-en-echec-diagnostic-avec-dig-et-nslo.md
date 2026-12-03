---
id: NET-007
titre: "Résolution DNS lente ou en échec : diagnostic avec dig et nslookup"
categorie: "Réseau > Services réseau"
niveau: N2
faq: false
mots_cles: [DNS lent, dig, nslookup, SERVFAIL, NXDOMAIN, timeout DNS, résolveur, TTL]
systemes: [Linux, Windows, résolveurs DNS]
references: ["man dig", "Resolve-DnsName"]
maj: 2026-12
---

## Symptômes

Sites qui mettent plusieurs secondes à commencer à charger, erreurs « nom introuvable » intermittentes.

## Diagnostic

```bash
dig www.exemple.fr                      # temps (Query time), statut (NOERROR/NXDOMAIN/SERVFAIL), serveur utilisé
dig @10.0.0.10 www.exemple.fr           # comparer serveur par serveur
dig @1.1.1.1 www.exemple.fr             # comparer avec un résolveur public
dig +trace www.exemple.fr               # suivre la délégation depuis la racine
dig www.exemple.fr +tcp                 # UDP filtré ou réponses volumineuses ?
```

Windows : `Resolve-DnsName www.exemple.fr -Server 10.0.0.10`, `Measure-Command { Resolve-DnsName www.exemple.fr -DnsOnly }`.

## Interprétation

- **NXDOMAIN** : le nom n'existe pas (faute de frappe, enregistrement manquant).
- **SERVFAIL** : le résolveur n'arrive pas à obtenir la réponse (DNSSEC invalide, serveurs faisant autorité injoignables).
- **Timeout** sur le premier serveur, réponse sur le second : le client attend l'expiration avant de basculer → lenteur.
- Query time élevé sur le résolveur interne mais pas en public : redirecteurs lents ou injoignables.

## Résolution

1. Retirer ou réparer le serveur DNS défaillant de la configuration des clients (DHCP option 006).
2. Corriger les redirecteurs du résolveur interne (ADS-003).
3. Autoriser UDP **et** TCP 53 vers les résolveurs.
4. SERVFAIL lié au DNSSEC d'un domaine externe : attendre la correction par son propriétaire (ou exception temporaire documentée).

## Vérification

`dig` répond en quelques millisecondes depuis les postes.

## Escalader si

Problème sur la zone publique de l'entreprise : vérifier chez le registraire/hébergeur DNS.
