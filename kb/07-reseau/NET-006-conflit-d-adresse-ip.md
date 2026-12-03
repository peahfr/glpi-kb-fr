---
id: NET-006
titre: "Conflit d'adresse IP"
categorie: "Réseau > Adressage"
niveau: N2
faq: false
mots_cles: [conflit d'adresse IP, adresse en double, arp, Windows a détecté un conflit, IP fixe, arping]
systemes: [Windows, Linux, équipements réseau]
references: ["arp -a", "man arping"]
maj: 2026-12
---

## Symptômes

« Windows a détecté un conflit d'adresse IP », connexion qui fonctionne par intermittence, serveur joignable une fois sur deux.

## Diagnostic

1. Trouver l'adresse MAC de l'autre équipement :

```bash
arping -I eth0 -c 3 10.0.10.50            # plusieurs MAC qui répondent = conflit (Linux)
```

   Windows : `ping 10.0.10.50` puis `arp -a | findstr 10.0.10.50` depuis plusieurs postes, et comparer.
2. Identifier l'équipement à partir de la MAC : préfixe constructeur (OUI), table ARP du routeur, puis port du commutateur (NET-024).

## Causes probables

- Adresse fixe configurée à la main dans la plage distribuée par le DHCP.
- Équipement remis en service avec son ancienne adresse.
- Deux équipements configurés avec la même adresse (imprimante, caméra, VM clonée).

## Résolution

1. Réattribuer une adresse à l'équipement fautif (réservation DHCP plutôt qu'adresse fixe).
2. Exclure de l'étendue DHCP les plages réservées aux adresses fixes.
3. Tenir à jour l'inventaire des adresses (IPAM, ou fiches GLPI des équipements).
4. Activer DHCP snooping + Dynamic ARP Inspection sur les commutateurs pour bloquer les adresses non attribuées.

## Vérification

`arping` ne renvoie plus qu'une seule adresse MAC et l'avertissement disparaît.

## Escalader si

La MAC en conflit change sans cesse : possible usurpation ARP (incident de sécurité).
