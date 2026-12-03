---
id: NET-025
titre: "Bind (named) : une zone ne se charge pas ou renvoie SERVFAIL"
categorie: "Réseau > DNS"
niveau: N3
faq: false
mots_cles: [Bind, named, named-checkzone, named-checkconf, SERVFAIL, numéro de série, zone transfer, rndc reload]
systemes: [BIND 9]
references: ["named-checkzone", "rndc"]
maj: 2026-12
---

## Symptômes

Après modification d'une zone, les noms ne se résolvent plus (`SERVFAIL`) ou les changements n'apparaissent pas sur les serveurs secondaires.

## Diagnostic

```bash
named-checkconf -z                                       # syntaxe et chargement de toutes les zones
named-checkzone entreprise.local /etc/bind/db.entreprise.local
journalctl -u named -n 50                                # "bind9" selon la distribution
dig @localhost entreprise.local SOA +short               # numéro de série servi
dig @ns2.entreprise.local entreprise.local SOA +short    # comparer avec le secondaire
```

## Causes probables

- Erreur de syntaxe dans le fichier de zone (point final manquant sur un nom complet, enregistrement mal formé) : la zone n'est pas chargée → SERVFAIL.
- **Numéro de série** non incrémenté : les secondaires ne récupèrent pas la modification.
- Transferts de zone refusés (`allow-transfer`, pare-feu TCP 53, clé TSIG).

## Résolution

1. Corriger la zone jusqu'à ce que `named-checkzone` affiche `OK`.
2. Incrémenter le numéro de série (format `AAAAMMJJNN`) à chaque modification.
3. Recharger : `rndc reload entreprise.local` ; forcer la mise à jour d'un secondaire : `rndc retransfer entreprise.local` (sur le secondaire).
4. Vérifier `allow-transfer` / `also-notify` et l'ouverture de TCP 53 entre primaire et secondaires.

## Vérification

Même numéro de série sur tous les serveurs et résolution correcte des enregistrements modifiés.

## Escalader si

Zone signée DNSSEC : vérifier la re-signature et la validité des signatures (SERVFAIL chez les résolveurs validants).
