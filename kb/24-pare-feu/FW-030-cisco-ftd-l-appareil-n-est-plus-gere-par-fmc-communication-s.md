---
id: FW-030
titre: "Cisco FTD : l'appareil n'est plus géré par FMC (communication sftunnel)"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco FTD, FMC, sftunnel, enregistrement, configure manager, TCP 8305]
systemes: [Cisco FTD 7.x, FMC]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Le FTD apparaît en rouge dans FMC (*communication issue*), plus aucun événement ni déploiement possible.

## Diagnostic

Sur le FTD :

```text
show managers
```

En mode expert, `sftunnel-status_large` (ou `sftunnel-status`) indique l'état du tunnel de gestion.

Vérifier la connectivité **TCP 8305** entre FMC et FTD (pare-feu intermédiaire, NAT, changement d'adresse).

## Causes probables

- Adresse IP de gestion modifiée d'un côté.
- TCP 8305 filtré.
- Certificats internes expirés après une très longue interruption.
- FTD réinitialisé ou remplacé (RMA).

## Résolution

1. Rétablir la connectivité réseau sur TCP 8305.
2. Si l'enregistrement est perdu : supprimer l'appareil dans FMC, puis sur le FTD :

```text
configure manager delete
configure manager add <IP du FMC> <clé d'enregistrement> [<NAT ID>]
```

et réenregistrer l'appareil dans FMC avec la même clé. Redéployer ensuite la politique.

## Vérification

`show managers` affiche `Registration: Completed` et l'appareil est vert dans FMC.

## Escalader si

Le réenregistrement échoue malgré une connectivité correcte : ticket TAC avec les journaux des deux côtés.
