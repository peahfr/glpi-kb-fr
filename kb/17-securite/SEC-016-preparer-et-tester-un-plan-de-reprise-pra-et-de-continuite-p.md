---
id: SEC-016
titre: "Préparer et tester un plan de reprise (PRA) et de continuité (PCA) informatique"
categorie: "Sécurité et réponse à incident > Continuité d'activité"
niveau: N3
faq: false
mots_cles: [PRA, PCA, plan de reprise d'activité, continuité, RTO, RPO, exercice de reprise, BIA, site de secours]
systemes: [Toutes infrastructures]
references: ["Guides ANSSI / ISO 22301"]
maj: 2026-12
---

## Symptômes

Audit, exigence client ou assurance : il faut démontrer que le SI peut redémarrer après un sinistre (incendie de salle, rançongiciel, panne d'hébergeur), dans des délais connus.

## Diagnostic

1. **Analyse d'impact (BIA)** avec les métiers : pour chaque application, durée d'interruption acceptable (**RTO**) et perte de données acceptable (**RPO**).
2. Dépendances techniques : annuaire, DNS, réseau, stockage, bases, applications (l'ordre de redémarrage en découle).
3. État actuel : sauvegardes (VIRT-010), réplication, site ou cloud de secours, documentation, contacts.

## Résolution

1. Rédiger le **PRA** : scénarios (perte de salle, rançongiciel, perte d'un fournisseur), rôles et cellule de crise, procédure de déclenchement, **ordre de reprise** (identité/DNS → réseau → stockage → bases → applications), procédures pas à pas — chacune pouvant être une fiche de cette base GLPI.
2. Stocker le PRA **hors du SI** (papier, espace externe) : il doit être accessible quand le SI est indisponible.
3. **Tester** au moins une fois par an : test sur table, puis restauration réelle d'un périmètre dans un environnement isolé ; mesurer les RTO/RPO obtenus.
4. Mettre à jour après chaque test et chaque changement d'architecture.
5. **PCA** côté métiers : modes dégradés (procédures papier, téléphonie de secours, accès alternatifs).

## Vérification

Compte rendu du dernier exercice avec RTO/RPO mesurés, écarts et plan d'action.

## Escalader si

RTO mesurés supérieurs aux besoins métiers : arbitrage budgétaire (réplication, site de secours) par la direction.
