---
id: LIN-028
titre: "Résolution DNS en panne sur un serveur Linux (systemd-resolved)"
categorie: "Linux > Réseau"
niveau: N2
faq: false
mots_cles: [DNS Linux, resolv.conf, systemd-resolved, resolvectl, Temporary failure in name resolution, 127.0.0.53]
systemes: [Ubuntu, Debian, RHEL]
references: ["man resolvectl", "man resolv.conf"]
maj: 2026-12
---

## Symptômes

`Temporary failure in name resolution`, `Could not resolve host`, alors que le ping vers une IP fonctionne.

## Diagnostic

```bash
cat /etc/resolv.conf             # "nameserver 127.0.0.53" = systemd-resolved
resolvectl status                # serveurs DNS réellement utilisés par interface
resolvectl query www.debian.org
dig @10.0.0.10 www.debian.org    # interroger directement un serveur précis
ls -l /etc/resolv.conf           # lien symbolique vers /run/systemd/resolve/stub-resolv.conf ?
```

## Causes probables

- Serveur DNS configuré injoignable ou incorrect (DHCP, netplan, NetworkManager).
- `/etc/resolv.conf` écrasé manuellement alors qu'il est géré par un service (modifications perdues au redémarrage).
- Flux UDP/TCP 53 sortant bloqué.

## Résolution

1. Configurer les DNS **à la source** :
   - Ubuntu (netplan) : `nameservers: addresses: [10.0.0.10, 10.0.0.11]` puis `netplan apply` (DEB-007) ;
   - Debian (ifupdown) : `dns-nameservers` dans `/etc/network/interfaces` ou `/etc/resolv.conf` si aucun gestionnaire n'est utilisé ;
   - RHEL (NetworkManager) : `nmcli con mod eth0 ipv4.dns "10.0.0.10 10.0.0.11" && nmcli con up eth0`.
2. Vider le cache : `resolvectl flush-caches`.
3. Domaine de recherche interne : `search entreprise.local` (ou `domains:` dans netplan).

## Vérification

`resolvectl query` et `getent hosts serveur.entreprise.local` répondent.

## Escalader si

Les serveurs DNS ne répondent pas depuis ce réseau : N2 réseau (NET-007).
