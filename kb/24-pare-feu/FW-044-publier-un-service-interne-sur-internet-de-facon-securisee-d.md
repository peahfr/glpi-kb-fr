---
id: FW-044
titre: "Publier un service interne sur Internet de façon sécurisée (DMZ, reverse proxy)"
categorie: "Pare-feu > Méthodes"
niveau: N3
faq: false
mots_cles: [DMZ, reverse proxy, publication, exposition internet, WAF, RDP exposé, sécurité]
systemes: [Pare-feu, Nginx, HAProxy, Traefik]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Un métier demande d'accéder « de l'extérieur » à une application interne (intranet, outil métier, GLPI, bureau à distance).

## Diagnostic

Questions à poser avant toute ouverture :
1. Qui doit y accéder ? (collaborateurs → VPN ou ZTNA ; partenaires ou public → publication)
2. L'application gère-t-elle une authentification forte (MFA, SSO) ?
3. Est-elle à jour et maintenue ?

## Résolution

1. **Jamais** d'exposition directe d'un service d'administration (RDP, SSH, interfaces d'administration, bases de données) : passer par le VPN (FW-005) ou un bastion.
2. Pour une application web : la placer derrière un **reverse proxy** en DMZ (Nginx, HAProxy, Traefik), qui termine TLS, filtre les chemins exposés et peut porter un WAF ; seul le reverse proxy est joignable depuis Internet.
3. Pare-feu : Internet → reverse proxy en 443 uniquement ; reverse proxy → serveur interne sur le seul port applicatif.
4. Ajouter l'authentification en amont si l'application est faible (SSO avec MFA).
5. Journaliser et superviser (tentatives de connexion, erreurs).

## Vérification

Un scan externe (depuis une connexion hors entreprise) ne montre que le port 443 du reverse proxy ; l'application fonctionne via son nom public avec un certificat valide.

## Escalader si

Le besoin concerne des données sensibles ou un grand public : analyse de risques avec le RSSI avant publication.
