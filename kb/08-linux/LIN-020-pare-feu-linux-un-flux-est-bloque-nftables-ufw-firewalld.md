---
id: LIN-020
titre: "Pare-feu Linux : un flux est bloqué (nftables, ufw, firewalld)"
categorie: "Linux > Réseau"
niveau: N2
faq: false
mots_cles: [pare-feu, nftables, iptables, ufw, firewalld, port bloqué, connection refused, timeout]
systemes: [Debian, Ubuntu, RHEL]
references: ["man nft", "man ufw", "man firewall-cmd"]
maj: 2026-12
---

## Symptômes

Le service fonctionne en local (`curl localhost:8080` répond) mais pas depuis une autre machine : *timeout* (paquets filtrés) ou *connection refused*.

## Diagnostic

1. Le service écoute-t-il sur toutes les interfaces ? `ss -tlnp` : `127.0.0.1:8080` = local uniquement ; `0.0.0.0:8080` ou `*:8080` = toutes.
2. Quel pare-feu est actif ?

```bash
ufw status verbose            # Ubuntu
firewall-cmd --list-all       # RHEL
nft list ruleset              # règles effectives (y compris celles générées par ufw/firewalld/Docker)
```

3. Tester depuis le client : `nc -vz serveur 8080`.

## Résolution

```bash
# ufw
ufw allow from 10.0.0.0/24 to any port 8080 proto tcp
# firewalld
firewall-cmd --permanent --add-port=8080/tcp && firewall-cmd --reload
# nftables natif (table inet filter)
nft add rule inet filter input tcp dport 8080 ip saddr 10.0.0.0/24 accept
```

- Si le service n'écoute qu'en local, corriger sa configuration (`listen 0.0.0.0` / `bind-address`).
- Rendre les règles nftables persistantes dans `/etc/nftables.conf`.
- Ouvrir au plus juste (source précise), pas `0.0.0.0/0`.

## Vérification

`nc -vz serveur 8080` réussit depuis le client.

## Escalader si

Le flux traverse un pare-feu réseau : demande d'ouverture de flux (NET-013).
