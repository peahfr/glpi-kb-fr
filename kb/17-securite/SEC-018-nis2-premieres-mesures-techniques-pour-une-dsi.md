---
id: SEC-018
titre: "NIS2 : premières mesures techniques pour une DSI"
categorie: "Sécurité et réponse à incident > Conformité"
niveau: N3
faq: false
mots_cles: [NIS2, conformité, ANSSI, MonEspaceNIS2, gestion des risques, notification d'incident, mesures de sécurité]
systemes: [Système d'information]
references: ["https://monespacenis2.cyber.gouv.fr", "https://eur-lex.europa.eu/eli/dir/2022/2555/oj"]
maj: 2026-12
---

## Symptômes

La direction demande si l'organisation est concernée par la directive européenne NIS2 et ce que la DSI doit mettre en place.

## Diagnostic

1. **Éligibilité** : elle dépend du secteur et de la taille de l'organisation. En France, l'ANSSI met à disposition le portail MonEspaceNIS2 pour vérifier si l'entité est concernée et s'enregistrer ; les obligations précises dépendent de la transposition nationale, dont le statut et le calendrier sont à vérifier sur ce portail.
2. **État des lieux** : comparer l'existant aux grandes familles de mesures de l'article 21 de la directive (analyse de risques, gestion des incidents, continuité, chaîne d'approvisionnement, sécurité des développements et de la maintenance, évaluation de l'efficacité, hygiène et formation, cryptographie, contrôle d'accès et gestion des actifs, authentification multifacteur).

## Résolution

Actions techniques prioritaires, utiles même hors obligation :
1. **Inventaire** à jour des actifs (GLPI) et des comptes à privilèges (ADS-025).
2. **MFA** pour tous les accès distants et les comptes d'administration.
3. **Sauvegardes** hors ligne testées (VIRT-008, VIRT-010) et plan de reprise (SEC-016).
4. **Journalisation centralisée** (FW-046, SEC-013) et procédure de **gestion d'incident** avec circuit de notification à l'autorité.
5. **Gestion des vulnérabilités** : correctifs dans des délais définis (SEC-008, SEC-021).
6. Exigences de sécurité dans les contrats fournisseurs et accès prestataires tracés (SEC-028).
7. Sensibilisation régulière des utilisateurs.

## Vérification

Une feuille de route est validée par la direction, avec un responsable et une échéance pour chaque mesure.

## Escalader si

Entité concernée : la gouvernance relève de la direction (responsabilité des dirigeants), avec le RSSI et le juridique, pas de la seule DSI.
