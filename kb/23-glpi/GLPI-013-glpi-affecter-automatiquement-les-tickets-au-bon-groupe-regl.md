---
id: GLPI-013
titre: "GLPI : affecter automatiquement les tickets au bon groupe (règles métier)"
categorie: "GLPI > Administration"
niveau: N2
faq: false
mots_cles: [GLPI, règles métier, affectation automatique, groupe technique, catégorie, moteur de règles]
systemes: [GLPI 10 / 11]
references: ["https://glpi-user-documentation.readthedocs.io/fr/latest/modules/administration/rules/"]
maj: 2026-12
---

## Symptômes

Tous les tickets arrivent dans une file unique et un technicien doit les répartir à la main ; certains restent sans affectation.

## Diagnostic

Définir la logique d'affectation : par catégorie (Réseau → groupe Réseau), par entité ou site, par demandeur (VIP), par source (e-mail, formulaire).

## Résolution

1. *Administration › Règles › Règles métier pour les tickets* › *Ajouter*.
2. **Critères** : par exemple « Catégorie » *est* « Réseau > VPN » ; plusieurs critères peuvent être combinés (ET / OU).
3. **Actions** : « Groupe de techniciens » *Assigner* « N2 Réseau » ; éventuellement « Urgence » ou « Observateur ».
4. Choisir à quel moment la règle s'applique (ajout, mise à jour) et activer la règle.
5. Ordonner les règles (de la plus précise à la plus générale) et cocher « Arrêter si la règle s'applique » si nécessaire.
6. Utiliser **Tester le moteur de règles** avec un exemple de ticket avant de mettre en service.
7. Prévoir une règle finale « par défaut » qui affecte au N1 pour qu'aucun ticket ne reste orphelin.

## Vérification

Un ticket de test créé avec la catégorie choisie est affecté automatiquement au bon groupe.

## Escalader si

Catégories trop nombreuses ou mal utilisées par les demandeurs : revoir l'arbre des catégories et les formulaires avant de multiplier les règles.
