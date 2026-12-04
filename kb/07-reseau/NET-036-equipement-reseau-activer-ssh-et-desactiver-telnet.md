---
id: NET-036
titre: "Équipement réseau : activer SSH et désactiver Telnet"
categorie: "Réseau > Cisco IOS / IOS-XE"
niveau: N2
faq: false
mots_cles: [Cisco, SSH, Telnet, crypto key generate rsa, vty, sécurité, durcissement]
systemes: [Cisco IOS, Cisco IOS-XE]
references: ["https://www.cisco.com", "https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

L'équipement est administré en Telnet (mots de passe en clair sur le réseau), ou SSH est refusé.

## Diagnostic

```text
show ip ssh
show running-config | section line vty
```

## Résolution

```text
configure terminal
 hostname SW-ACCES-01
 ip domain name entreprise.local
 crypto key generate rsa modulus 3072
 ip ssh version 2
 username netadmin privilege 15 secret <mot de passe robuste>
 line vty 0 15
  transport input ssh
  login local
  exec-timeout 10 0
  access-class ADMIN-ONLY in
 exit
 ip access-list standard ADMIN-ONLY
  permit 10.0.99.0 0.0.0.255
end
write memory
```

- L'ACL `ADMIN-ONLY` limite l'administration au réseau d'administration.
- Idéalement, authentifier les administrateurs via RADIUS/TACACS+ avec un compte local de secours.

## Vérification

`ssh netadmin@SW-ACCES-01` fonctionne depuis le réseau d'administration, Telnet est refusé, et une connexion depuis un autre réseau échoue.

## Escalader si

Équipement trop ancien pour SSH v2 ou pour des clés de 3072 bits : planifier son remplacement.
