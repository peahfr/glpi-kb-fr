---
id: SEC-017
titre: "Préparer un audit ISO 27001 : preuves techniques attendues"
categorie: "Sécurité et réponse à incident > Conformité"
niveau: N3
faq: false
mots_cles: [ISO 27001, audit, preuves, revue des accès, gestion des vulnérabilités, journalisation, sauvegardes, Annexe A, SMSI]
systemes: [Toutes infrastructures]
references: ["ISO/IEC 27001:2022 et 27002:2022"]
maj: 2026-12
---

## Symptômes

L'entreprise prépare une certification ISO 27001 (ou un audit client/assureur) et l'équipe technique doit fournir des preuves de l'application des mesures.

## Diagnostic

L'auditeur vérifie que ce qui est écrit dans les politiques est **réellement appliqué et tracé**. Repérer les mesures techniques de l'Annexe A qui vous concernent et, pour chacune, la preuve disponible.

## Résolution

Preuves typiques à préparer (souvent directement extractibles de GLPI et des outils) :

| Domaine | Preuves |
|---|---|
| Gestion des actifs | inventaire à jour (GLPI Agent), propriétaires identifiés |
| Contrôle d'accès | procédures d'arrivée/départ (UTIL-006, UTIL-007) et tickets associés, **revues des accès** périodiques signées, MFA, comptes à privilèges limités |
| Vulnérabilités et correctifs | rapports de scan, tickets de correction, délais (SEC-008) |
| Journalisation | configuration de journalisation et centralisation (SEC-013, SUP-008), rétention |
| Sauvegardes | politique, rapports de réussite, **comptes rendus de tests de restauration** (VIRT-008) |
| Gestion des changements | tickets de changement avec validation et retour arrière |
| Incidents | registre des incidents de sécurité, retours d'expérience |
| Continuité | PRA et exercice (SEC-016) |
| Cryptographie | chiffrement des postes (BitLocker), TLS (WEB-009), gestion des certificats (SUP-006) |

Organiser les preuves par mesure, datées, et vérifier leur cohérence avec la déclaration d'applicabilité.

## Vérification

Chaque mesure applicable dispose d'au moins une preuve récente et vérifiable.

## Escalader si

Mesures déclarées mais non appliquées : les signaler au responsable du SMSI avant l'audit (plan d'action).
