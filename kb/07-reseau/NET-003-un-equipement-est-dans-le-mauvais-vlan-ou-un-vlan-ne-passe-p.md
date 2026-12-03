---
id: NET-003
titre: "Un équipement est dans le mauvais VLAN ou un VLAN ne passe pas sur un trunk"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [VLAN, trunk, switchport access vlan, allowed vlan, native vlan, 802.1Q, mauvais réseau]
systemes: [Cisco IOS, Aruba, HPE, Ubiquiti, Proxmox, VMware]
references: ["show vlan brief", "show interfaces trunk"]
maj: 2026-12
---

## Symptômes

Le poste obtient une adresse d'un autre réseau (ex. réseau invité), ou aucune adresse sur un VLAN récemment créé ; une VM ne joint pas son réseau.

## Diagnostic

```
show vlan brief                              ! le VLAN existe-t-il sur ce commutateur ?
show interfaces Gi1/0/12 switchport          ! mode access/trunk, VLAN d'accès
show interfaces trunk                        ! VLAN autorisés et actifs sur les liens montants
show mac address-table interface Gi1/0/12
```

Suivre le chemin complet : port d'accès → commutateur d'étage → lien montant (trunk) → cœur → interface VLAN (passerelle).

## Causes probables

- Port d'accès configuré dans le mauvais VLAN.
- VLAN créé sur le cœur mais absent d'un commutateur intermédiaire, ou non autorisé sur un trunk (`switchport trunk allowed vlan`).
- VLAN natif différent aux deux extrémités d'un trunk.
- Côté virtualisation : étiquette VLAN absente sur la carte de la VM ou pont non « VLAN aware ».

## Résolution

```
vlan 30
 name COMPTA
interface Gi1/0/12
 switchport mode access
 switchport access vlan 30
interface Te1/1/1
 switchport trunk allowed vlan add 30      ! « add » : ne pas écraser la liste existante !
```

Attention : `switchport trunk allowed vlan 30` sans `add` **remplace** la liste et coupe tous les autres VLAN du lien.

Hyperviseurs : étiquette VLAN sur la carte réseau virtuelle (Proxmox : champ *VLAN Tag* avec un pont *VLAN aware* ; VMware : groupe de ports avec l'ID VLAN).

## Vérification

Le poste reçoit une adresse du bon réseau et joint sa passerelle.

## Escalader si

Besoin de créer un nouveau VLAN de bout en bout (routage, DHCP, pare-feu) : changement à planifier.
