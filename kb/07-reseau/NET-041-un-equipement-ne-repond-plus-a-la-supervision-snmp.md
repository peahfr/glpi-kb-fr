---
id: NET-041
titre: "Un équipement ne répond plus à la supervision SNMP"
categorie: "Réseau > Supervision réseau"
niveau: N2
faq: false
mots_cles: [SNMP, snmpwalk, communauté, SNMPv3, supervision, UDP 161, timeout]
systemes: [Cisco, Aruba, Fortinet, imprimantes, onduleurs, Zabbix, LibreNMS]
references: ["https://www.net-snmp.org"]
maj: 2026-12
---

## Symptômes

L'outil de supervision affiche un équipement (commutateur, pare-feu, onduleur, imprimante) en « SNMP indisponible » alors que le ping répond.

## Diagnostic

Depuis le serveur de supervision :

```bash
snmpwalk -v2c -c <communauté> 10.0.0.1 sysDescr
snmpwalk -v3 -l authPriv -u supervision -a SHA -A '<mdp auth>' -x AES -X '<mdp chiffrement>' 10.0.0.1 sysDescr
```

- *Timeout* : flux UDP 161 filtré, mauvaise communauté ou mauvais identifiants v3, ou adresse source non autorisée par l'ACL SNMP de l'équipement.
- Réponse correcte : le problème est dans la configuration de la supervision.

## Causes probables

- Équipement remplacé ou réinitialisé (configuration SNMP perdue).
- Nouveau serveur de supervision avec une autre adresse, absent de l'ACL SNMP.
- Passage de SNMPv2c à SNMPv3 d'un seul côté.
- Pare-feu intermédiaire qui bloque UDP 161.

## Résolution

1. Reconfigurer SNMP sur l'équipement (de préférence v3 avec authentification et chiffrement).
2. Autoriser l'adresse du serveur de supervision dans l'ACL SNMP.
3. Ouvrir UDP 161 (et 162 pour les traps) sur les pare-feux intermédiaires.
4. Aligner les paramètres dans l'outil de supervision.

## Vérification

`snmpwalk` répond et l'équipement repasse au vert dans la supervision.

## Escalader si

Communauté `public` encore utilisée sur le parc : planifier la migration vers SNMPv3 (risque de fuite d'informations).
