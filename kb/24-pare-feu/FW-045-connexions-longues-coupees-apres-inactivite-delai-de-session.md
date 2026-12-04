---
id: FW-045
titre: "Connexions longues coupées après inactivité (délai de session du pare-feu)"
categorie: "Pare-feu > Méthodes"
niveau: N2
faq: false
mots_cles: [timeout de session, TCP idle timeout, keepalive, connexion coupée, SSH coupé, base de données, pare-feu]
systemes: [FortiGate, Cisco ASA, Palo Alto, Stormshield, pfSense]
references: ["https://docs.fortinet.com", "https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Une session SSH, une connexion applicative à une base de données ou un client lourd se coupe après quelques dizaines de minutes d'inactivité (« connection reset », application qui fige puis se reconnecte).

## Diagnostic

1. Mesurer la durée avant coupure : si elle est constante (par exemple 60 min), c'est très probablement le **délai d'inactivité TCP** du pare-feu qui supprime la session.
2. Comparer avec la valeur configurée : FortiGate (`set session-ttl` par règle ou par service, 3600 s par défaut), Cisco ASA (`timeout conn 1:00:00`), Palo Alto (délai TCP de l'application ou global).

## Résolution

1. Solution préférée : activer des **keepalive** côté application ou système, avec un intervalle inférieur au délai du pare-feu :
   - client SSH : `ServerAliveInterval 300` dans `~/.ssh/config` ;
   - Linux : `net.ipv4.tcp_keepalive_time = 600` ;
   - pilotes de bases de données : option keepalive de la chaîne de connexion.
2. Sinon, augmenter le délai **uniquement pour ce flux** (service ou règle dédiée), jamais globalement.

## Vérification

La connexion reste ouverte au-delà de l'ancienne durée de coupure.

## Escalader si

Les coupures ne sont pas régulières : chercher plutôt un basculement HA, une instabilité de lien ou un problème de MTU.
