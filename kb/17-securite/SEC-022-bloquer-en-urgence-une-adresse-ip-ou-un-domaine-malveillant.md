---
id: SEC-022
titre: "Bloquer en urgence une adresse IP ou un domaine malveillant"
categorie: "Sécurité et réponse à incident > Réponse à incident"
niveau: N2
faq: false
mots_cles: [blocage IP, domaine malveillant, IOC, indicateur de compromission, pare-feu, DNS, proxy, EDR]
systemes: [FortiGate, Palo Alto, pfSense, DNS Windows, Defender for Endpoint, Exchange Online]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

Une campagne d'hameçonnage ou une alerte CERT fournit des **indicateurs** (adresses IP, domaines, URL, hash) à bloquer rapidement.

## Diagnostic

1. Vérifier la source et la fiabilité des indicateurs.
2. Rechercher d'abord s'ils ont déjà été vus : journaux du pare-feu, du proxy, du DNS, de la messagerie (trace, ENTRA-006) et de l'EDR. Un poste qui a déjà contacté le domaine doit être traité (SEC-005).

## Résolution

Bloquer à plusieurs niveaux, en documentant chaque ajout (date, source, ticket) :
1. **Pare-feu** : objet ou groupe « IOC-bloqués » utilisé dans une règle de refus en haut de la politique (entrant et sortant).
2. **DNS** : zone de blocage ou politique DNS qui renvoie une réponse vide pour le domaine.
3. **Messagerie** : liste d'expéditeurs et de domaines bloqués (Defender for Office 365 : *Tenant Allow/Block List*), purge des messages déjà reçus.
4. **EDR** : indicateurs personnalisés (hash, domaine) en mode bloquer.
5. **Proxy / filtrage web** : catégorie personnalisée bloquée.

## Vérification

Un test (résolution DNS, accès web depuis un poste de test) est refusé et le refus apparaît dans les journaux.

## Escalader si

Indicateurs déjà présents dans les journaux internes : incident de sécurité à ouvrir, préserver les preuves (SEC-010).
