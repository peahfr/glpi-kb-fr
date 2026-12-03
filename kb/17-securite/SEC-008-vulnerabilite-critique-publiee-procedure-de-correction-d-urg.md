---
id: SEC-008
titre: "Vulnérabilité critique publiée : procédure de correction d'urgence"
categorie: "Sécurité et réponse à incident > Gestion des vulnérabilités"
niveau: N2
faq: false
mots_cles: [CVE critique, KEV CISA, patch d'urgence, zero-day, CVSS, EPSS, CERT-FR, inventaire, contournement]
systemes: [Toutes plateformes]
references: ["Catalogue CISA KEV", "Avis et alertes CERT-FR", "EPSS (FIRST)"]
maj: 2026-12
---

## Symptômes

Alerte CERT-FR, vulnérabilité ajoutée au catalogue **KEV** de la CISA (exploitée activement), annonce d'un éditeur ou article de presse sur une faille critique touchant un produit utilisé.

## Diagnostic

1. **Suis-je concerné ?** Rechercher le produit et la version dans l'inventaire (GLPI : logiciels et versions remontés par l'agent ; scanners de vulnérabilités).
2. **Exposition** : l'équipement est-il accessible depuis Internet (VPN, pare-feu, messagerie, serveur web) ? Priorité absolue si oui.
3. **Priorisation** : exploitation active (KEV, avis CERT-FR « alerte ») > preuve de concept publique > score CVSS seul. Le score EPSS aide à estimer la probabilité d'exploitation.

## Résolution

1. Créer un ticket/changement d'urgence dans GLPI, avec la liste des actifs concernés.
2. Appliquer le **correctif** de l'éditeur ; à défaut, la **mesure de contournement** publiée (désactivation d'un service, règle de filtrage) en attendant.
3. Équipements exposés et vulnérables depuis plusieurs jours : rechercher des **traces de compromission** (indicateurs publiés par l'éditeur/CERT-FR), car le correctif ne supprime pas un accès déjà obtenu.
4. Vérifier l'application du correctif (version, scan de vulnérabilité).
5. Communiquer l'avancement (tableau : actifs, statut, date).

## Vérification

Tous les actifs concernés sont corrigés ou protégés, vérifiés par un scan, et le ticket documente les actions.

## Escalader si

Indicateurs de compromission retrouvés : basculer en réponse à incident (SEC-010).
