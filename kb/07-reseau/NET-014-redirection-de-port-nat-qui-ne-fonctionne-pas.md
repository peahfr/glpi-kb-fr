---
id: NET-014
titre: "Redirection de port (NAT) qui ne fonctionne pas"
categorie: "Réseau > Pare-feu"
niveau: N2
faq: false
mots_cles: [NAT, redirection de port, port forwarding, DNAT, VIP, hairpin NAT, NAT reflection, publication serveur]
systemes: [FortiGate, pfSense, OPNsense, routeurs]
references: ["Virtual IP (FortiGate)", "Port Forward (pfSense)"]
maj: 2026-12
---

## Symptômes

Un service publié sur l'IP publique (ex. 443 vers un serveur interne) est injoignable depuis Internet, ou depuis l'intérieur seulement via l'IP publique.

## Diagnostic

1. Tester depuis **l'extérieur** (connexion 4G, service de test de port) et non depuis le réseau interne.
2. Le serveur interne répond-il en local sur le port ?
3. Le serveur a-t-il le pare-feu comme **passerelle par défaut** (sinon la réponse part ailleurs) ?
4. Journaux du pare-feu : le paquet arrive-t-il ? Est-il traduit puis autorisé ?

## Causes probables

- Règle NAT présente mais pas la **règle de filtrage** qui autorise le trafic traduit (ou l'inverse).
- Passerelle du serveur incorrecte (réponse asymétrique, NET-015).
- Opérateur/box en amont qui filtre ou double NAT.
- Test depuis l'interne sans **NAT de réflexion** (hairpin).

## Résolution

1. Créer la paire NAT + règle d'autorisation (sur FortiGate : objet VIP utilisé dans une politique ; sur pfSense : *Port Forward* avec règle associée).
2. Corriger la passerelle du serveur.
3. En double NAT (box opérateur), mettre la box en mode bridge ou rediriger le port sur la box vers le pare-feu.
4. Accès interne : utiliser un DNS interne qui renvoie l'IP privée (*split DNS*), préférable au NAT de réflexion.
5. Limiter les sources si possible et publier de préférence derrière un reverse proxy/WAF.

## Vérification

Le service répond depuis une connexion externe.

## Escalader si

Publication d'un service d'administration (RDP, SSH, interface d'un équipement) : à refuser ; utiliser un VPN ou un bastion.
