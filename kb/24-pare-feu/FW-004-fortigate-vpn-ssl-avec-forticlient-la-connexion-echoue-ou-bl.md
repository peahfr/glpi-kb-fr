---
id: FW-004
titre: "FortiGate : VPN SSL avec FortiClient, la connexion échoue ou bloque à 40 % / 98 %"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, FortiClient, VPN SSL, 98 %, 40 %, sslvpn, télétravail, permission denied]
systemes: [FortiGate, FortiOS 7.x, FortiClient]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Un utilisateur en télétravail ne parvient pas à se connecter avec FortiClient : erreur d'identifiants, blocage à 40 %, ou connexion qui reste à 98 %.

## Diagnostic

1. Côté FortiGate, suivre la tentative en direct :

```text
diagnose debug application sslvpn -1
diagnose debug enable
```

2. Lister les sessions : `get vpn ssl monitor`.
3. Côté poste : journaux FortiClient (*Paramètres > Journalisation > Exporter*).

**Version importante** : à partir de FortiOS 7.6.3, le mode tunnel du VPN SSL n'est plus proposé et Fortinet recommande de migrer vers le VPN IPsec avec FortiClient (FW-005). Vérifiez la version et les notes de publication avant de dépanner.

## Causes probables

- **Échec immédiat / identifiants** : mot de passe expiré, utilisateur absent du groupe autorisé dans le portail, serveur LDAP/RADIUS injoignable (FW-016).
- **Blocage à 40 %** : authentification ou certificat (certificat serveur non reconnu, double authentification non validée).
- **Blocage à 98 %** : le tunnel est établi mais la configuration réseau du poste échoue (adaptateur virtuel FortiClient défectueux, conflit avec un autre VPN, plage d'adresses du portail épuisée).
- Connecté mais rien ne fonctionne : voir NET-010.

## Résolution

1. Vérifier le compte (AD, MFA) et le groupe utilisateur associé au portail.
2. Blocage à 98 % : redémarrer le poste, réparer ou réinstaller FortiClient (version supportée par le firmware), désactiver les autres clients VPN.
3. Plage d'adresses : agrandir le pool attribué aux clients.

## Vérification

`get vpn ssl monitor` affiche l'utilisateur avec une adresse attribuée, et le poste joint une ressource interne.

## Escalader si

Plusieurs utilisateurs échouent en même temps : vérifier certificat serveur expiré, licence, et charge du FortiGate (FW-009).
