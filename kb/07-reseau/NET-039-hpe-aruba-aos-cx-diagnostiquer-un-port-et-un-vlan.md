---
id: NET-039
titre: "HPE Aruba AOS-CX : diagnostiquer un port et un VLAN"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [Aruba, AOS-CX, HPE, commutateur, VLAN, LLDP, diagnostic port]
systemes: [HPE Aruba Networking CX 6000 / 6100 / 6300, AOS-CX 10.x]
references: ["https://www.arubanetworks.com/techdocs/AOS-CX/help_portal/Content/home.htm"]
maj: 2026-12
---

## Symptômes

Un équipement branché sur un commutateur Aruba CX n'a pas de réseau, ou se trouve dans le mauvais VLAN.

## Diagnostic

```text
show interface brief
show interface 1/1/5
show vlan port 1/1/5
show lldp neighbor-info 1/1/5
show mac-address-table port 1/1/5
show logging -r
```

- `show interface` : état, vitesse, erreurs.
- `show vlan port` : VLAN d'accès ou VLAN autorisés en trunk.
- `show lldp neighbor-info` : ce qui est réellement branché (téléphone, borne, commutateur).

## Causes probables

- Port administrativement désactivé (`shutdown`) ou en erreur.
- VLAN d'accès incorrect, ou VLAN non autorisé sur le trunk montant.
- Authentification 802.1X ou MAC refusée (port en attente d'autorisation).

## Résolution

```text
configure terminal
interface 1/1/5
    no shutdown
    vlan access 20
exit
write memory
```

Pour un trunk : `vlan trunk allowed 10,20,30`. Pour 802.1X, voir NET-011.

## Vérification

`show interface 1/1/5` indique `up`, la MAC de l'équipement apparaît dans le bon VLAN, et le poste obtient une adresse.

## Escalader si

Les erreurs physiques augmentent : câble ou SFP, voir NET-033.
