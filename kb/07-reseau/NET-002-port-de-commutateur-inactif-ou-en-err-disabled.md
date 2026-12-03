---
id: NET-002
titre: "Port de commutateur inactif ou en « err-disabled »"
categorie: "Réseau > Commutation"
niveau: N2
faq: false
mots_cles: [port down, err-disabled, port-security, BPDU guard, show interfaces status, lien inactif, notconnect]
systemes: [Cisco IOS, Aruba, HPE, Ubiquiti, Juniper]
references: ["show interfaces status err-disabled", "show errdisable recovery"]
maj: 2026-12
---

## Symptômes

Aucun voyant sur la prise réseau, poste sans lien, ou port qui s'est désactivé tout seul après le branchement d'un équipement.

## Diagnostic

```
show interfaces status                     ! notconnect / err-disabled / disabled
show interfaces Gi1/0/12
show interfaces status err-disabled        ! raison : psecure-violation, bpduguard, loopback…
show logging | include Gi1/0/12
show port-security interface Gi1/0/12
```

Vérifier aussi le brassage (la prise murale correspond-elle bien à ce port ?) et le câble avec un testeur.

## Causes probables

- **port-security** : une adresse MAC différente de celle apprise (nouveau PC, mini-switch ajouté sous le bureau).
- **BPDU guard** : un commutateur ou un point d'accès a été branché sur un port d'accès (protection contre les boucles).
- Port administrativement désactivé (`shutdown`), câble ou brassage défectueux, négociation de vitesse en échec.

## Résolution

1. Supprimer la cause (retirer le mini-switch, mettre à jour l'adresse autorisée).
2. Réactiver le port :

```
interface Gi1/0/12
 shutdown
 no shutdown
```

3. port-security : `clear port-security sticky interface Gi1/0/12` si l'équipement autorisé a changé.
4. Optionnel : réactivation automatique après un délai (`errdisable recovery cause psecure-violation` + `errdisable recovery interval 300`).

## Vérification

`show interfaces status` indique `connected` et le poste obtient une adresse IP.

## Escalader si

Violations répétées sur de nombreux ports : équipement non autorisé ou boucle (NET-004).
