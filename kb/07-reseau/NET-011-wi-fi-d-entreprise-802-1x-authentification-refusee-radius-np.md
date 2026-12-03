---
id: NET-011
titre: "Wi-Fi d'entreprise 802.1X : authentification refusée (RADIUS / NPS)"
categorie: "Réseau > Wi-Fi"
niveau: N3
faq: false
mots_cles: [802.1X, RADIUS, NPS, PEAP, EAP-TLS, événement 6273, Reason Code 16, certificat RADIUS, WPA2-Entreprise]
systemes: [Windows Server NPS, FreeRADIUS, Aruba, Cisco, UniFi]
references: ["Événements NPS 6272 / 6273", "Reason Codes NPS"]
maj: 2026-12
---

## Symptômes

Le poste ne se connecte pas au Wi-Fi d'entreprise (« Impossible de se connecter à ce réseau »), alors que d'autres le peuvent.

## Diagnostic

Sur le serveur **NPS** : Observateur d'événements > Sécurité, événement **6273** (accès refusé) avec un **Reason Code** :

| Reason Code | Signification |
|---|---|
| 16 | Identifiants incorrects (mot de passe, compte verrouillé : UTIL-001) |
| 48 | Aucune stratégie réseau ne correspond (groupe AD, condition) |
| 65 | Accès refusé dans les propriétés du compte (onglet Appel entrant) |
| 22 / 23 | Problème de certificat (EAP) |
| 8 | Compte inexistant / mauvais format d'identifiant |

FreeRADIUS : `freeradius -X` (mode debug) montre le détail.

Côté client : `netsh wlan show wlanreport`.

## Causes probables

- Mot de passe changé, compte verrouillé ou expiré.
- Poste/utilisateur absent du groupe autorisé par la stratégie réseau.
- **Certificat du serveur RADIUS expiré** ou non approuvé par le client (touche tout le monde à la fois).
- EAP-TLS : certificat client absent, expiré ou révoqué (CRL inaccessible).

## Résolution

1. Corriger le compte ou l'appartenance au groupe.
2. Renouveler le certificat du serveur NPS et le sélectionner dans la stratégie (Méthodes d'authentification > PEAP > Modifier) ; déployer le profil Wi-Fi par GPO/Intune avec validation du certificat serveur.
3. EAP-TLS : vérifier l'inscription automatique des certificats et l'accessibilité de la CRL depuis le serveur RADIUS.

## Vérification

Événement **6272** (accès accordé) et connexion Wi-Fi établie.

## Escalader si

Échec généralisé : certificat RADIUS, serveur NPS indisponible ou secret partagé modifié sur le contrôleur Wi-Fi.
