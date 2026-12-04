---
id: FW-014
titre: "FortiGate : le filtrage web bloque un site légitime"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N1
faq: false
mots_cles: [FortiGate, filtrage web, FortiGuard, catégorie, site bloqué, web filter, exception]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://www.fortiguard.com/webfilter"]
maj: 2026-12
---

## Symptômes

Un utilisateur obtient une page de blocage FortiGuard (« Web Page Blocked ») sur un site dont il a besoin pour travailler.

## Diagnostic

1. Noter l'URL exacte, la catégorie affichée sur la page de blocage et l'heure.
2. *Log & Report > Security Events > Web Filter* : retrouver l'événement (utilisateur, profil appliqué, catégorie).
3. Vérifier la catégorie sur le site public de FortiGuard (recherche d'URL).

## Résolution

1. Site mal classé : demander une **reclassification** depuis le site FortiGuard (gratuit, traité en général sous quelques jours).
2. Besoin immédiat et justifié : ajouter le domaine dans le **filtre d'URL statique** du profil avec l'action *Exempt* ou *Allow* (validation selon la politique de sécurité, numéro de ticket en commentaire).
3. Catégorie entière nécessaire pour un service : créer un profil dédié pour le groupe concerné plutôt que d'ouvrir à tous.

## Vérification

L'utilisateur accède au site ; le journal montre l'action *passthrough* ou *exempt*.

## Escalader si

Le site est classé « malveillant » ou « hameçonnage » : ne pas créer d'exception sans analyse par l'équipe sécurité (SEC-004).
