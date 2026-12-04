---
id: LIN-033
titre: "Configurer une adresse IP fixe avec nmcli (NetworkManager)"
categorie: "Linux > Réseau Linux"
niveau: N2
faq: false
mots_cles: [nmcli, NetworkManager, IP fixe, RHEL, Rocky, connexion, DNS, passerelle]
systemes: [RHEL 8 / 9 / 10, Rocky Linux, AlmaLinux, Fedora]
references: ["https://networkmanager.dev/docs/api/latest/nmcli.html"]
maj: 2026-12
---

## Symptômes

Un serveur doit passer d'une adresse DHCP à une adresse fixe, ou sa configuration réseau est perdue après un redémarrage.

## Diagnostic

```bash
nmcli device status
nmcli connection show
ip -br addr
```

Repérer le **nom de la connexion** (différent parfois du nom de l'interface).

## Résolution

```bash
nmcli connection modify "ens192" \
  ipv4.method manual \
  ipv4.addresses 10.0.30.21/24 \
  ipv4.gateway 10.0.30.1 \
  ipv4.dns "10.0.10.10 10.0.10.11" \
  ipv4.dns-search entreprise.local \
  connection.autoconnect yes
nmcli connection up "ens192"
```

- Faire la modification depuis la **console** (ou une session qui survivra au changement d'adresse) pour ne pas perdre la main.
- Les profils sont stockés dans `/etc/NetworkManager/system-connections/` : ne pas les éditer pendant que NetworkManager les utilise, sans `nmcli connection reload` ensuite.

## Vérification

`ip -br addr`, `ip route` et `resolvectl status` (ou `cat /etc/resolv.conf`) affichent les bonnes valeurs, et la configuration persiste après un redémarrage.

## Escalader si

Le serveur a plusieurs interfaces et des routes particulières : documenter la topologie avant de modifier (routes statiques, LIN-028 pour le DNS).
