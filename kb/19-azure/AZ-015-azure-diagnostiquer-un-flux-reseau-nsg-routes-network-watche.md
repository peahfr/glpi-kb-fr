---
id: AZ-015
titre: "Azure : diagnostiquer un flux réseau (NSG, routes, Network Watcher)"
categorie: "Microsoft Azure > Réseau"
niveau: N3
faq: false
mots_cles: [Network Watcher, vérification du flux IP, tronçon suivant, résolution des problèmes de connexion, NSG effectif, UDR, journaux de flux, Azure Firewall]
systemes: [Azure Virtual Network, Network Watcher]
references: ["az network watcher test-ip-flow", "az network watcher show-next-hop"]
maj: 2026-12
---

## Symptômes

Deux ressources Azure (ou une ressource et un site distant) ne communiquent pas, sans raison évidente.

## Diagnostic

Outils **Network Watcher** :

```bash
# Le NSG autorise-t-il ce flux ? Quelle règle s'applique ?
az network watcher test-ip-flow -g rg-app --vm vm-web01 --direction Outbound --protocol TCP \
  --local 10.1.1.4:60000 --remote 10.2.0.10:1433
# Par où part le trafic ? (Internet, appliance virtuelle, passerelle VPN, peering)
az network watcher show-next-hop -g rg-app --vm vm-web01 --source-ip 10.1.1.4 --dest-ip 10.2.0.10
```

Portail : **Résolution des problèmes de connexion** (test de bout en bout, avec la latence et le tronçon fautif), **règles de sécurité effectives** et **routes effectives** de la carte réseau.

## Causes probables

- Règle NSG (sur la carte **ou** le sous-réseau) ; les deux s'appliquent.
- Route définie par l'utilisateur (UDR) qui envoie vers un pare-feu (Azure Firewall, appliance) dont la règle bloque — ou routage asymétrique (NET-015).
- Peering sans « transit par passerelle » ou sans transfert du trafic.
- Résolution DNS privée incorrecte (AZ-010).

## Résolution

Corriger la règle ou la route identifiée ; consulter les journaux d'Azure Firewall ; activer les **journaux de flux de réseau virtuel** pour l'analyse historique.

## Vérification

`test-ip-flow` renvoie *Allow* et la connexion applicative fonctionne.

## Escalader si

Topologie hub-and-spoke gérée par une équipe centrale : demande d'ouverture de flux (NET-013).
