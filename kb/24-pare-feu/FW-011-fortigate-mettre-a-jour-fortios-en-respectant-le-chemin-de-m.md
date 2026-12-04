---
id: FW-011
titre: "FortiGate : mettre à jour FortiOS en respectant le chemin de mise à jour"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, FortiOS, mise à jour, upgrade path, firmware, HA, vulnérabilité]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com/upgrade-tool"]
maj: 2026-12
---

## Symptômes

Une vulnérabilité critique (PSIRT Fortinet) impose une mise à jour, ou la version installée n'est plus maintenue.

## Diagnostic

1. Version actuelle : `get system status`.
2. Chemin de mise à jour : l'outil officiel *Upgrade Path Tool* de Fortinet indique les versions intermédiaires obligatoires entre la version actuelle et la cible.
3. Lire les **notes de publication** de chaque version : fonctions retirées (par exemple le mode tunnel du VPN SSL en 7.6.3), changements de comportement, modèles supportés.

## Résolution

1. **Sauvegarder** la configuration (FW-012) et noter l'état de référence (tunnels up, sessions, routes).
2. Planifier une fenêtre de maintenance et un plan de retour arrière (image précédente conservée sur la partition alternative).
3. En cluster HA : la mise à jour « sans interruption » bascule les membres l'un après l'autre ; vérifier que l'option est active.
4. Appliquer chaque étape du chemin, en vérifiant après chacune que l'équipement redémarre correctement.
5. Après la mise à jour : tunnels, VPN nomades, authentifications, journaux, FortiGuard (FW-018).

## Vérification

`get system status` affiche la version cible, `get system ha status` montre les deux membres synchronisés, et les tests de référence passent.

## Escalader si

L'équipement ne redémarre pas : accès console, démarrage sur la partition de secours depuis le menu de boot, puis support Fortinet.
