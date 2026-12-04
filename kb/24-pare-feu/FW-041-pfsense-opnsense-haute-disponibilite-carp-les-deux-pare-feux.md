---
id: FW-041
titre: "pfSense / OPNsense : haute disponibilité CARP, les deux pare-feux sont maîtres"
categorie: "Pare-feu > pfSense et OPNsense"
niveau: N3
faq: false
mots_cles: [CARP, pfSense, OPNsense, haute disponibilité, pfsync, VHID, split brain, XMLRPC]
systemes: [pfSense 2.7+, OPNsense 24.x+]
references: ["https://docs.opnsense.org", "https://docs.netgate.com"]
maj: 2026-12
---

## Symptômes

Les deux pare-feux affichent l'état *MASTER* pour la même adresse virtuelle (*split brain*), ou le secondaire ne prend pas le relais.

## Diagnostic

1. *Status › CARP* sur chaque membre : état par adresse virtuelle (VHID).
2. Les annonces CARP (protocole IP 112, multicast 224.0.0.18) doivent circuler entre les deux membres sur chaque interface.
3. Vérifier la synchronisation d'état (pfsync) et de configuration (XMLRPC) dans la page de haute disponibilité.

## Causes probables

- Commutateur qui filtre le multicast ou isole les ports (*port isolation*, IGMP snooping mal configuré).
- VHID en conflit avec un autre équipement du même réseau (VRRP, autre cluster).
- Mot de passe CARP ou VHID différents entre les membres.
- Règle de pare-feu qui bloque CARP ou pfsync sur l'interface de synchronisation.

## Résolution

1. Autoriser le protocole CARP sur toutes les interfaces concernées et pfsync sur l'interface dédiée.
2. Choisir des VHID uniques sur chaque réseau.
3. Corriger la configuration du commutateur (multicast).
4. Resynchroniser la configuration depuis le primaire.

## Vérification

Un seul membre est *MASTER* par VHID ; la mise en maintenance du primaire (*Enter Persistent CARP Maintenance Mode*) fait basculer proprement.

## Escalader si

Basculements intempestifs : examiner les journaux système et la charge du commutateur.
