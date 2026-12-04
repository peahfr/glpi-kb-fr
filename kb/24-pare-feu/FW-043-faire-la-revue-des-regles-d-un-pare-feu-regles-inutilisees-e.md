---
id: FW-043
titre: "Faire la revue des règles d'un pare-feu (règles inutilisées et trop larges)"
categorie: "Pare-feu > Méthodes"
niveau: N3
faq: false
mots_cles: [revue de règles, pare-feu, règles inutilisées, any any, hit count, conformité, ISO 27001]
systemes: [FortiGate, Cisco ASA, Palo Alto, Stormshield, pfSense, OPNsense]
references: ["https://cyber.gouv.fr"]
maj: 2026-12
---

## Symptômes

La politique de filtrage a grossi pendant des années : règles « any », doublons, règles dont personne ne connaît l'usage. Un audit (ISO 27001, assurance cyber) demande une revue documentée.

## Diagnostic

1. Exporter la politique (sauvegarde ou export CSV).
2. Récupérer les **compteurs d'utilisation** par règle sur une période représentative (au moins 90 jours) : *hit count* sur FortiGate et Palo Alto, `show access-list` sur ASA (compteurs `hitcnt`).
3. Repérer : règles jamais utilisées, règles avec « any » en source, destination ou service, règles masquées par une règle plus large placée au-dessus, règles sans commentaire.

## Résolution

1. Pour chaque règle douteuse, identifier un propriétaire (application, équipe) ; sans propriétaire, la désactiver (pas la supprimer) pendant une période d'observation.
2. Remplacer les règles larges par des règles précises, à partir des journaux réels.
3. Imposer un commentaire avec le numéro de demande et une date de revue pour toute nouvelle règle (NET-013).
4. Planifier une revue annuelle et conserver le compte rendu comme preuve d'audit (SEC-017).

## Vérification

La politique ne contient plus de règle « any/any » non justifiée, chaque règle a un propriétaire, et le compte rendu de revue est archivé.

## Escalader si

Règles larges imposées par une application ancienne : inscrire le risque au registre des risques et le faire accepter formellement.
