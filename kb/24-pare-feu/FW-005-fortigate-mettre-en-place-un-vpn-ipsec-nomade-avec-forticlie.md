---
id: FW-005
titre: "FortiGate : mettre en place un VPN IPsec nomade avec FortiClient (remplacement du VPN SSL)"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, FortiClient, IPsec dial-up, IKEv2, migration VPN SSL, télétravail, EAP]
systemes: [FortiGate, FortiOS 7.4 / 7.6, FortiClient]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Le VPN SSL en mode tunnel doit être remplacé (fin de prise en charge dans FortiOS 7.6.3, exposition fréquente aux vulnérabilités), ou les utilisateurs nomades d'un nouveau tunnel IPsec ne se connectent pas.

## Diagnostic

1. Version de FortiOS (`get system status`) et de FortiClient : les deux doivent être compatibles.
2. Flux autorisés depuis Internet jusqu'au FortiGate : **UDP 500 et 4500** (ou IKE sur TCP selon la version et la configuration).
3. Debug à la connexion d'un utilisateur test :

```text
diagnose vpn ike log filter rem-addr4 <IP publique du client>
diagnose debug application ike -1
diagnose debug enable
```

## Résolution

1. *VPN > IPsec Wizard* : modèle **Remote Access**, client **FortiClient**, IKEv2, authentification utilisateur via groupe (LDAP/RADIUS avec MFA).
2. Pool d'adresses dédié, DNS interne, *split tunneling* limité aux réseaux internes (ou *full tunnel* si la politique l'impose).
3. Règle de pare-feu : interface du tunnel → LAN, limitée aux ressources nécessaires, avec journalisation.
4. Déployer le profil FortiClient (EMS ou fichier de configuration) en pilote, puis généraliser.
5. Désactiver ensuite le VPN SSL : `config vpn ssl settings` / `set status disable` (si l'option existe sur votre version), et retirer le port d'écoute.

## Vérification

L'utilisateur pilote se connecte, reçoit une adresse du pool, joint ses ressources ; `diagnose vpn ike gateway list` montre sa session.

## Escalader si

Échecs uniquement depuis certains réseaux (hôtels, 4G) : UDP filtré, envisager IKE sur TCP si votre version le permet.
