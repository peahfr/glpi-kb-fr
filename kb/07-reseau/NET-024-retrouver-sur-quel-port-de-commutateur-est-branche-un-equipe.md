---
id: NET-024
titre: "Retrouver sur quel port de commutateur est branché un équipement"
categorie: "Réseau > Outils"
niveau: N2
faq: false
mots_cles: [adresse MAC, table MAC, show mac address-table, localiser équipement, LLDP, CDP, port switch, ARP]
systemes: [Cisco, Aruba, HPE, UniFi]
references: ["show mac address-table", "show lldp neighbors"]
maj: 2026-12
---

## Symptômes

Il faut localiser physiquement un poste, une imprimante ou un équipement inconnu (conflit IP, équipement suspect, brassage à documenter).

## Diagnostic

1. Obtenir l'adresse MAC à partir de l'IP : `arp -a` depuis une machine du même réseau, ou table ARP de la passerelle (`show ip arp 10.0.10.50`).
2. Chercher la MAC dans la table du commutateur (format Cisco `aabb.ccdd.eeff`) :

```
show mac address-table address aabb.ccdd.eeff
```

3. Si le port trouvé est un **lien vers un autre commutateur** (plusieurs MAC apprises, voisin LLDP/CDP), passer sur ce commutateur et recommencer :

```
show lldp neighbors          ! ou show cdp neighbors
```

4. Arrivé sur un port d'accès avec une seule MAC : c'est le bon port.

## Résolution

- Noter la correspondance port ↔ prise murale ↔ équipement dans la documentation de brassage (et sur la fiche GLPI de l'équipement : l'inventaire GLPI Agent / NetDiscovery peut remonter ces liens automatiquement).
- Pour un équipement suspect : désactiver le port (`shutdown`) et prévenir la sécurité.

## Vérification

L'équipement est localisé physiquement et sa prise est identifiée.

## Escalader si

La MAC n'apparaît dans aucune table : équipement sur un réseau Wi-Fi (rechercher dans le contrôleur) ou derrière un NAT.
