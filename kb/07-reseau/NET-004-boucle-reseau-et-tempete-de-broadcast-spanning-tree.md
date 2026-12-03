---
id: NET-004
titre: "Boucle réseau et tempête de broadcast (Spanning Tree)"
categorie: "Réseau > Commutation"
niveau: N3
faq: false
mots_cles: [boucle réseau, tempête de broadcast, spanning tree, STP, RSTP, BPDU guard, topology change, réseau saturé]
systemes: [Cisco IOS, Aruba, HPE, Juniper]
references: ["show spanning-tree", "show spanning-tree detail | include ieee|occurr|from"]
maj: 2026-12
---

## Symptômes

Tout un étage ou tout le site devient inutilisable d'un coup : voyants des commutateurs qui clignotent frénétiquement, CPU des commutateurs à 100 %, pertes massives de paquets.

## Diagnostic

```
show processes cpu sorted
show interfaces | include line protocol|input rate|broadcasts
show spanning-tree detail | include ieee|occurr|from|is exec   ! changements de topologie et leur origine
show mac address-table move update / show logging | include FLAP  ! MAC qui « oscillent » entre deux ports
```

Repérer le port avec un trafic de broadcast anormal et suivre les changements de topologie jusqu'au commutateur fautif.

## Causes probables

- Câble branché entre deux prises murales, ou mini-switch/téléphone IP qui crée une boucle.
- Spanning Tree désactivé ou incompatible (mélange de modes, équipement grand public qui ne transmet pas les BPDU).
- Deux liens entre commutateurs sans agrégation ni STP.

## Résolution

1. **Urgence** : désactiver le port qui inonde (`shutdown`), ou débrancher le câble suspect ; si inconnu, isoler les commutateurs d'accès un par un.
2. Durcir :

```
spanning-tree mode rapid-pvst
interface range Gi1/0/1 - 48
 spanning-tree portfast
 spanning-tree bpduguard enable
 storm-control broadcast level 5.00
```

3. Définir explicitement la racine STP sur le cœur (`spanning-tree vlan 1-4094 root primary`).
4. Agrégations de liens entre commutateurs en LACP (NET-020).

## Vérification

CPU des commutateurs normal, plus de changements de topologie répétés, réseau stable.

## Escalader si

Boucle récurrente sans cause physique trouvée : audit complet de la topologie STP.
