---
id: ADS-003
titre: "DNS interne : un nom ne se résout pas"
categorie: "Windows Server et Active Directory > DNS"
niveau: N2
faq: false
mots_cles: [DNS, résolution de nom, nslookup, Resolve-DnsName, enregistrement A, redirecteurs, zone, nettoyage]
systemes: [Windows Server 2016+]
references: ["Resolve-DnsName", "dnscmd"]
maj: 2026-12
---

## Symptômes

« Impossible de trouver l'adresse du serveur », accès à `\\serveur` impossible alors que l'IP fonctionne, ou un nom pointe vers une ancienne IP.

## Diagnostic

```powershell
Resolve-DnsName srv-appli.entreprise.local
Resolve-DnsName srv-appli.entreprise.local -Server DC01   # interroger un DC précis
ipconfig /all | findstr /i "DNS"                           # quels serveurs DNS le client utilise
```

- Le client utilise-t-il bien les DNS internes (et pas 8.8.8.8 ou la box) ?
- L'enregistrement existe-t-il dans la zone (console DNS) ? Avec la bonne IP ?

## Causes probables

- Client configuré avec un DNS public : il ne peut pas résoudre les noms internes.
- Enregistrement absent (serveur en IP fixe sans enregistrement dynamique) ou ancien enregistrement non nettoyé.
- Cache client/serveur obsolète.
- Redirecteurs inaccessibles (pour les noms Internet).

## Résolution

1. Corriger les DNS du client (DHCP option 006 ou configuration fixe) pour pointer vers les DC.
2. Créer/corriger l'enregistrement : `Add-DnsServerResourceRecordA -ZoneName entreprise.local -Name srv-appli -IPv4Address 10.0.0.25 -CreatePtr`.
3. Vider les caches : `ipconfig /flushdns` (client), `Clear-DnsServerCache` (serveur).
4. Activer le **nettoyage** (vieillissement) des enregistrements obsolètes sur la zone et le serveur, avec prudence (7 + 7 jours).
5. Noms Internet : vérifier les **redirecteurs** (Propriétés du serveur DNS > Redirecteurs).

## Vérification

`Resolve-DnsName` renvoie la bonne IP depuis le client.

## Escalader si

Zone intégrée AD différente d'un DC à l'autre : problème de réplication (ADS-001).
