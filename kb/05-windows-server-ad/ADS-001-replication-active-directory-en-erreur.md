---
id: ADS-001
titre: "Réplication Active Directory en erreur"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N2
faq: false
mots_cles: [réplication AD, repadmin, dcdiag, erreur 1722, 8453, 8606, tombstone, USN rollback]
systemes: [Windows Server 2016+]
references: ["repadmin /replsummary", "dcdiag /v"]
maj: 2026-12
---

## Symptômes

Un utilisateur créé sur un DC n'existe pas sur un autre, des changements de mot de passe ne s'appliquent que sur un site, des GPO diffèrent selon les DC.

## Diagnostic

```cmd
repadmin /replsummary
repadmin /showrepl * /csv > repl.csv
dcdiag /v /c /e > dcdiag.txt
```

Codes fréquents : **1722** (serveur RPC indisponible → réseau, pare-feu, DNS), **1256**, **8453** (accès refusé à la réplication), **8524** (DNS), **8606** / **8614** (DC hors ligne au-delà de la durée de vie des objets supprimés, *tombstone lifetime*, 180 jours par défaut).

## Causes probables

- DNS : les DC ne se résolvent pas entre eux (enregistrements `_msdcs` absents ou erronés).
- Ports RPC filtrés entre sites (135 + plage dynamique 49152-65535).
- Heure décalée (> 5 min, ADS-007).
- DC restauré depuis un instantané de VM (USN rollback).

## Résolution

1. Corriger le DNS : chaque DC doit pointer vers un autre DC puis vers lui-même ; `ipconfig /registerdns` puis `net stop netlogon && net start netlogon` pour réenregistrer les SRV.
2. Ouvrir les flux entre DC, vérifier avec `Test-NetConnection DC02 -Port 135`.
3. Forcer la réplication : `repadmin /syncall /AdeP`.
4. DC au-delà du tombstone ou en USN rollback : ne pas forcer ; le **rétrograder** (si besoin `dcpromo /forceremoval` ou suppression des métadonnées avec `ntdsutil`), puis le repromouvoir.

## Vérification

`repadmin /replsummary` n'affiche aucune erreur, `dcdiag` passe les tests *Replications* et *Advertising*.

## Escalader si

USN rollback ou corruption de base NTDS : intervention N3, sauvegarde de l'état système préalable obligatoire.
