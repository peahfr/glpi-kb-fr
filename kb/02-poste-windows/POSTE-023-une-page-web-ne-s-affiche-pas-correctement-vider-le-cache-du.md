---
id: POSTE-023
titre: "Une page web ne s'affiche pas correctement : vider le cache du navigateur"
categorie: "Poste de travail Windows > Navigateurs"
niveau: N1
faq: true
mots_cles: [navigateur, cache, cookies, Edge, Chrome, page blanche, site ne s'affiche pas, Ctrl F5]
systemes: [Microsoft Edge, Google Chrome, Mozilla Firefox]
references: ["https://support.microsoft.com/microsoft-edge"]
maj: 2026-12
---

## Symptômes

Un site (intranet, application web) s'affiche mal, reste blanc, boucle sur la page de connexion, ou montre une ancienne version.

## Diagnostic

1. Le problème touche-t-il un seul site ou tous ? Tous les sites : voir POSTE-006.
2. Le site fonctionne-t-il dans une fenêtre de **navigation privée** (`Ctrl + Maj + N` dans Edge/Chrome) ? Si oui, le cache ou une extension est en cause.

## Résolution

1. Recharger la page en ignorant le cache : `Ctrl + F5`.
2. Vider le cache et les cookies **du site concerné** : cliquer sur le cadenas à gauche de l'adresse › *Cookies et données du site* › supprimer.
3. Vider tout le cache : `Ctrl + Maj + Suppr` › cocher « Images et fichiers en cache » et « Cookies » › période « Toutes les périodes ». (Vous serez déconnecté des sites.)
4. Désactiver les extensions une par une si la navigation privée fonctionnait.
5. Essayer un autre navigateur pour comparer.

## Vérification

Le site s'affiche correctement en navigation normale.

## Escalader si

Le site ne fonctionne dans aucun navigateur ni sur d'autres postes : problème côté serveur, transmettre au N2 avec l'adresse et une capture d'écran.
