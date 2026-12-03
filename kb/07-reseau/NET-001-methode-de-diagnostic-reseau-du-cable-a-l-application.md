---
id: NET-001
titre: "Méthode de diagnostic réseau : du câble à l'application"
categorie: "Réseau > Méthodologie"
niveau: N2
faq: false
mots_cles: [diagnostic réseau, modèle OSI, ping, traceroute, Test-NetConnection, nc, méthode, couches]
systemes: [Windows, Linux, équipements réseau]
references: ["Test-NetConnection", "man traceroute", "man nc"]
maj: 2026-12
---

## Symptômes

« Le réseau ne marche pas » : symptôme vague à transformer en diagnostic précis.

## Diagnostic

Toujours remonter les couches dans l'ordre et noter le premier point qui échoue :

| Étape | Windows | Linux | Si ça échoue |
|---|---|---|---|
| 1. Lien physique | voyants, `Get-NetAdapter` | `ip -br link`, `ethtool eth0` | câble, port, NET-002 |
| 2. Adresse IP | `ipconfig /all` | `ip -br a` | DHCP (ADS-004), VLAN (NET-003) |
| 3. Passerelle | `ping <passerelle>` | `ping <passerelle>` | VLAN, ARP, conflit IP (NET-006) |
| 4. Réseau distant | `tracert 10.20.0.5` | `traceroute -n 10.20.0.5` | routage, pare-feu (NET-013) |
| 5. DNS | `Resolve-DnsName nom` | `dig nom` | NET-007 |
| 6. Port du service | `Test-NetConnection srv -Port 443` | `nc -vz srv 443` | pare-feu, service arrêté |
| 7. Application | navigateur, `curl -v` | `curl -v` | proxy, TLS, application |

Questions clés : **qui** est touché (un poste, un étage, un site, tout le monde) ? **depuis quand** ? **qu'est-ce qui a changé** ?

## Résolution

Traiter la couche défaillante avec la fiche correspondante. Un `ping` qui échoue ne prouve pas une panne (ICMP souvent filtré) : tester le port réel du service.

## Vérification

Le test de la couche applicative réussit depuis le poste de l'utilisateur.

## Escalader si

Le problème est entre deux sites ou chez l'opérateur : ouvrir un ticket opérateur avec les résultats de `traceroute`/`mtr` (NET-018).
