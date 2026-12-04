---
id: FW-022
titre: "Cisco ASA : capturer le trafic et lire les paquets rejetés (show asp drop)"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N2
faq: false
mots_cles: [Cisco ASA, capture, asp drop, pcap, show capture, paquets rejetés]
systemes: [Cisco ASA 9.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Il faut prouver qu'un flux arrive sur l'ASA et comprendre pourquoi il est rejeté.

## Diagnostic

```text
capture CAPIN interface inside match ip host 10.0.30.25 host 10.0.40.10
capture CAPOUT interface dmz match ip host 10.0.30.25 host 10.0.40.10
capture CAPDROP type asp-drop all
show capture CAPIN
show capture CAPDROP | include 10.0.30.25
show asp drop
```

- `CAPIN` / `CAPOUT` : le paquet entre-t-il, ressort-il ?
- `asp-drop` : paquets rejetés par le moteur, avec le motif (`acl-drop`, `tcp-not-syn`, `rpf-violated`, `inspect-dns-pak-too-long`…).
- Téléchargement en pcap depuis un navigateur : `https://<ip-asa>/admin/capture/CAPIN/pcap`.

## Résolution

Selon le motif de rejet :
- `acl-drop` : ACL manquante (FW-021) ;
- `rpf-violated` : vérification de chemin retour active sans route correspondante ;
- `tcp-not-syn` : paquet hors session, souvent routage asymétrique (NET-015) ;
- aucun paquet dans `CAPIN` : le trafic n'arrive pas jusqu'à l'ASA (routage amont, VLAN).

Supprimer les captures après usage : `no capture CAPIN`, `no capture CAPOUT`, `no capture CAPDROP`.

## Vérification

`CAPIN` et `CAPOUT` montrent l'échange complet, et `show asp drop` n'augmente plus pour ce motif.

## Escalader si

Rejets massifs inexpliqués (inspection, limites de connexions) : ouvrir un ticket TAC avec les sorties `show asp drop` et les captures.
