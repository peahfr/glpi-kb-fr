---
id: FW-036
titre: "Stormshield SNS : un flux est bloqué, lire les journaux et vérifier la politique"
categorie: "Pare-feu > Stormshield"
niveau: N2
faq: false
mots_cles: [Stormshield, SNS, filtrage, politique, journaux, flux bloqué, règle]
systemes: [Stormshield Network Security 4.x / 5.x]
references: ["https://documentation.stormshield.eu"]
maj: 2026-12
---

## Symptômes

Une application ne joint pas un serveur à travers un pare-feu Stormshield SNS.

## Diagnostic

1. *Monitoring › Logs* (vue « Trafic réseau » ou « Alarmes ») : filtrer sur l'IP source et l'IP destination ; noter l'action et la règle appliquée.
2. Vérifier quelle **politique de filtrage** est active (plusieurs politiques peuvent exister, une seule est appliquée).
3. Contrôler l'ordre des règles : la première règle qui correspond est appliquée, et la dernière règle est généralement un blocage de tout le reste.
4. Pour une analyse fine, une capture est possible en ligne de commande (accès SSH administrateur) avec `tcpdump` sur l'interface concernée.

## Causes probables

- Règle absente, ou placée sous une règle de blocage plus large.
- Objet réseau incorrect (masque, groupe incomplet).
- Règle de translation (NAT) qui modifie l'adresse avant le filtrage.
- Protection applicative (alarme IPS) qui coupe la connexion : visible dans les alarmes.

## Résolution

1. Créer la règle la plus précise possible (source, destination, port), avec un commentaire indiquant le ticket.
2. La positionner au bon endroit, puis **activer** la politique modifiée.
3. Alarme IPS légitime : ajuster la configuration de l'alarme pour ce flux, après validation sécurité.

## Vérification

Le journal montre l'action « passer » sur la nouvelle règle et l'application fonctionne.

## Escalader si

Blocage par une alarme de sécurité sur un flux métier critique : décision conjointe avec le RSSI.
