---
id: NET-027
titre: "OPNsense / pfSense : flux bloqué alors qu'une règle l'autorise"
categorie: "Réseau > Pare-feu"
niveau: N2
faq: false
mots_cles: [OPNsense, pfSense, règle de pare-feu, ordre des règles, interface, états, reset states, live view, alias]
systemes: [OPNsense, pfSense]
references: ["Firewall > Log Files > Live View", "Diagnostics > States"]
maj: 2026-12
---

## Symptômes

Une règle d'autorisation existe mais le trafic reste bloqué, ou une règle de blocage ne bloque pas une connexion existante.

## Diagnostic

1. **Live View** des journaux (*Firewall > Log Files > Live View*) filtrée sur l'IP : quelle règle agit (cliquer sur l'entrée pour le détail) ? Activer la journalisation sur les règles concernées.
2. Règles évaluées **à l'interface d'entrée** du trafic (règle sur LAN pour un trafic venant du LAN), **de haut en bas**, la première qui correspond s'applique (*quick*).
3. Règles **flottantes** et règles de groupes d'interfaces : évaluées avant les règles d'interface.
4. **États** existants : une connexion déjà établie continue tant que son état existe, même après ajout d'une règle de blocage.

## Résolution

1. Placer la règle sur la bonne interface et au-dessus des règles de blocage qui correspondent aussi.
2. Vérifier les **alias** (contenu à jour, résolution DNS pour les alias d'hôtes).
3. Après modification, **Appliquer les changements**, puis réinitialiser les états concernés (*Diagnostics > States* : filtrer et supprimer, ou *Reset states* en dernier recours, qui coupe toutes les connexions).
4. Vérifier le NAT (redirection de port sans règle associée : NET-014) et le routage retour (NET-015).

## Vérification

Live View affiche le trafic autorisé par la règle attendue.

## Escalader si

Comportement incohérent en haute disponibilité (CARP) : synchronisation de configuration et d'états entre les deux nœuds.
