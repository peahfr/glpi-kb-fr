---
id: NET-017
titre: "BGP : session down ou routes non annoncées"
categorie: "Réseau > Routage dynamique"
niveau: N3
faq: false
mots_cles: [BGP, session BGP, Idle, Active, Connect, OpenSent, prefix-list, route-map, AS, eBGP multihop]
systemes: [Cisco IOS, FortiGate, Juniper, FRRouting, Azure/AWS (BGP)]
references: ["show ip bgp summary", "show ip bgp neighbors"]
maj: 2026-12
---

## Symptômes

Session BGP avec l'opérateur, un autre site ou le cloud (ExpressRoute, Direct Connect, VPN BGP) qui ne monte pas, ou routes absentes.

## Diagnostic

```
show ip bgp summary                       ! état et nombre de préfixes reçus
show ip bgp neighbors 192.0.2.1 | include state|reset|error
show ip bgp neighbors 192.0.2.1 advertised-routes
show ip bgp neighbors 192.0.2.1 received-routes   ! nécessite soft-reconfiguration inbound
```

| État | Cause probable |
|---|---|
| Idle | pas de route vers le voisin, configuration refusée, préfixes max atteints |
| Connect / Active | TCP 179 n'aboutit pas : filtrage, mauvaise IP source, voisin non configuré |
| OpenSent / OpenConfirm | numéro d'AS ou mot de passe MD5 incorrect, *router-id* en conflit |
| Established, 0 préfixe | filtres (*prefix-list*, *route-map*) ou réseaux non présents en table |

## Résolution

1. Vérifier IP du voisin, numéros d'AS, mot de passe MD5, source de la session (`update-source` pour un voisinage sur loopback) et `ebgp-multihop` si le voisin n'est pas directement connecté.
2. Autoriser TCP 179 sur le chemin.
3. Annonces : le réseau annoncé (`network`) doit exister **exactement** dans la table de routage ; vérifier les filtres sortants.
4. Après modification des politiques : `clear ip bgp 192.0.2.1 soft`.

## Vérification

Session **Established** avec le nombre de préfixes attendu, dans les deux sens.

## Escalader si

Session avec un opérateur : ouvrir un ticket opérateur avec les journaux.
