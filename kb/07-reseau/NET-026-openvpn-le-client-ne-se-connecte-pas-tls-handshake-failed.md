---
id: NET-026
titre: "OpenVPN : le client ne se connecte pas (TLS handshake failed)"
categorie: "Réseau > VPN"
niveau: N2
faq: false
mots_cles: [OpenVPN, TLS handshake failed, TLS key negotiation failed, certificat client, CRL, tls-crypt, verb 4, UDP 1194]
systemes: [OpenVPN 2.6, OPNsense, pfSense]
references: ["Journal OpenVPN (verb 4)"]
maj: 2026-12
---

## Symptômes

Le client affiche `TLS key negotiation failed to occur within 60 seconds` ou `TLS Error: TLS handshake failed`, ou se connecte puis se déconnecte (`AUTH_FAILED`).

## Diagnostic

Augmenter la verbosité (`verb 4`) côté client et serveur, et comparer les journaux.

| Message | Cause probable |
|---|---|
| `TLS key negotiation failed` sans réponse du serveur | port UDP/TCP 1194 filtré, mauvaise adresse, protocole UDP/TCP différent |
| `tls-crypt unwrap error` / `HMAC authentication failed` | clé `tls-auth`/`tls-crypt` différente ou absente |
| `certificate verify failed` / `CRL has expired` | certificat client expiré ou révoqué, **CRL expirée** sur le serveur |
| `AUTH_FAILED` | identifiants (LDAP/RADIUS) refusés, compte verrouillé (UTIL-001) |
| `cipher not negotiated` | algorithmes incompatibles (`data-ciphers`) entre client ancien et serveur récent |

## Résolution

1. Ouvrir le port et vérifier l'adresse publique/le NAT du serveur (NET-014).
2. Redistribuer un profil client à jour (certificat, clé `tls-crypt`, `data-ciphers`).
3. Renouveler le certificat client ; **republier la CRL** avant son expiration (sinon plus personne ne se connecte).
4. Corriger le compte de l'utilisateur dans l'annuaire.

## Vérification

Connexion établie (`Initialization Sequence Completed`) et ressources internes accessibles (sinon NET-010).

## Escalader si

Échec pour tous les utilisateurs simultanément : CRL ou certificat du serveur expiré, service arrêté.
