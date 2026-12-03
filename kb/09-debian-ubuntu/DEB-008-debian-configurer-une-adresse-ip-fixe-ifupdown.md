---
id: DEB-008
titre: "Debian : configurer une adresse IP fixe (ifupdown)"
categorie: "Debian et Ubuntu > Réseau"
niveau: N2
faq: false
mots_cles: [/etc/network/interfaces, ifupdown, IP fixe Debian, ifup, ifdown, networking.service]
systemes: [Debian 11/12/13]
references: ["man interfaces"]
maj: 2026-12
---

## Symptômes

Un serveur Debian (installation sans NetworkManager) doit passer en IP fixe.

## Diagnostic

```bash
ip -br a
systemctl status networking
cat /etc/network/interfaces
```

## Résolution

`/etc/network/interfaces` :

```
auto lo
iface lo inet loopback

auto ens18
iface ens18 inet static
    address 10.0.10.26/24
    gateway 10.0.10.1
    dns-nameservers 10.0.0.10 10.0.0.11     # nécessite le paquet resolvconf ; sinon éditer /etc/resolv.conf
    dns-search entreprise.local
```

Appliquer (depuis la **console** de préférence, une erreur coupe l'accès SSH) :

```bash
ifdown ens18 && ifup ens18
# ou
systemctl restart networking
```

Pour une modification à distance sans risque, programmer un retour en arrière : sauvegarder le fichier, puis `(sleep 120 && cp /etc/network/interfaces.bak /etc/network/interfaces && systemctl restart networking) &` avant d'appliquer, et annuler la tâche (`kill %1`) une fois la connexion confirmée.

## Vérification

Adresse visible avec `ip a`, passerelle joignable, configuration conservée après redémarrage.

## Escalader si

Configuration avancée (bonding, VLAN, pont pour la virtualisation) : vérifier les paquets `ifenslave` / `vlan` / `bridge-utils`.
