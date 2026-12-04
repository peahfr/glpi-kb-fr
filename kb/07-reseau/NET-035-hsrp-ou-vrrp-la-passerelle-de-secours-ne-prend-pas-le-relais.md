---
id: NET-035
titre: "HSRP ou VRRP : la passerelle de secours ne prend pas le relais"
categorie: "Réseau > Routage"
niveau: N3
faq: false
mots_cles: [HSRP, VRRP, passerelle redondante, preempt, track, standby, haute disponibilité]
systemes: [Cisco IOS, IOS-XE, NX-OS, autres constructeurs (VRRP)]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Lors de la panne du cœur de réseau principal, les postes perdent leur passerelle ; ou les deux équipements se croient actifs.

## Diagnostic

```text
show standby brief
show vrrp brief
show logging | include HSRP|VRRP
```

- État attendu : un équipement `Active` (HSRP) ou `Master` (VRRP), l'autre `Standby` / `Backup`.
- Deux `Active` : les annonces ne passent pas entre les deux équipements (VLAN non transporté, filtrage multicast).

## Causes probables

- VLAN absent du lien entre les deux cœurs.
- Groupe, version ou authentification différents.
- `preempt` absent : le principal ne reprend pas son rôle après réparation.
- Suivi (`track`) de l'interface montante non configuré : le principal reste actif alors que sa sortie est coupée.

## Résolution

1. Vérifier que le VLAN circule entre les deux équipements.
2. Aligner groupe, version, priorité et authentification.
3. Ajouter `standby <groupe> preempt` et un suivi de l'interface montante :

```text
track 10 interface Te1/1/1 line-protocol
interface Vlan10
 standby 10 track 10 decrement 20
```

## Vérification

En coupant l'interface montante du principal, le secondaire devient actif en quelques secondes et les postes conservent leur connectivité.

## Escalader si

Basculements fréquents : rechercher une instabilité de lien ou une charge CPU élevée sur l'un des équipements.
