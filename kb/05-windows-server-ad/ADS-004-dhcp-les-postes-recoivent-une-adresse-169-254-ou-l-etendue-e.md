---
id: ADS-004
titre: "DHCP : les postes reçoivent une adresse 169.254 ou l'étendue est pleine"
categorie: "Windows Server et Active Directory > DHCP"
niveau: N2
faq: false
mots_cles: [DHCP, 169.254, APIPA, étendue pleine, baux, Get-DhcpServerv4ScopeStatistics, relais DHCP]
systemes: [Windows Server 2016+]
references: ["Get-DhcpServerv4ScopeStatistics", "Get-DhcpServerv4Lease"]
maj: 2026-12
---

## Symptômes

Les nouveaux postes ou téléphones obtiennent une adresse en **169.254.x.x** (APIPA) et n'ont pas de réseau.

## Diagnostic

```powershell
Get-DhcpServerv4ScopeStatistics -ComputerName DHCP01 | Select ScopeId, Free, InUse, PercentageInUse
Get-DhcpServerv4Scope -ComputerName DHCP01 | Select ScopeId, State, LeaseDuration
Get-Service DHCPServer -ComputerName DHCP01
```

- Étendue à 100 % ? Étendue désactivée ? Service arrêté ?
- Un seul VLAN touché → relais DHCP (`ip helper-address`) manquant sur le routeur/commutateur (NET-005).
- Serveur DHCP **autorisé** dans l'AD ? (`Get-DhcpServerInDC`)

## Causes probables

- Étendue saturée : réseau invité, BYOD, bail trop long (8 jours par défaut).
- Serveur DHCP arrêté ou non autorisé.
- Relais DHCP absent après création d'un nouveau VLAN.
- Serveur DHCP non autorisé (box, routeur Wi-Fi) qui distribue de mauvaises adresses (« DHCP sauvage »).

## Résolution

1. Réduire la durée de bail sur les réseaux à forte rotation (ex. 4 h pour les invités) : `Set-DhcpServerv4Scope -ScopeId 10.0.50.0 -LeaseDuration 04:00:00`.
2. Agrandir l'étendue ou supprimer les baux obsolètes.
3. Activer/autoriser le serveur, redémarrer le service.
4. Ajouter le relais DHCP sur l'interface VLAN.
5. Mettre en place le **basculement DHCP** (failover) entre deux serveurs pour la haute disponibilité.

## Vérification

`ipconfig /renew` sur un poste attribue une adresse du bon réseau.

## Escalader si

Adresses distribuées par un serveur inconnu : localiser le DHCP sauvage avec le N3 réseau (DHCP snooping).
