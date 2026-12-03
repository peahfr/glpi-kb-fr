---
id: MSO-004
titre: "Outlook lent ou fichier OST trop volumineux"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [Outlook lent, OST, fichier de données, mode Exchange mis en cache, synchronisation lente, ost corrompu]
systemes: [Outlook classique, Microsoft 365]
references: ["%LOCALAPPDATA%\\Microsoft\\Outlook"]
maj: 2026-12
---

## Symptômes

Outlook est lent à s'ouvrir, à basculer entre dossiers ou à rechercher ; messages qui arrivent en retard ; erreurs de synchronisation.

## Diagnostic

1. Taille du fichier `.ost` dans `%LOCALAPPDATA%\Microsoft\Outlook` (au-delà de 20-30 Go, les performances se dégradent).
2. Paramètre de mise en cache : Fichier > Paramètres du compte > le compte > **Modifier** > curseur « Télécharger le courrier pour les ».
3. Boîtes partagées ajoutées en mode « mises en cache » (elles grossissent l'OST).

## Résolution

1. Réduire la période de mise en cache à **1 an** (voire 6 mois) : les messages plus anciens restent consultables en ligne.
2. Désactiver la mise en cache des boîtes partagées : Paramètres du compte > Modifier > **Plus de paramètres** > Avancé > décocher « Télécharger les dossiers partagés ».
3. Si l'OST est corrompu : fermer Outlook, renommer le fichier `.ost` en `.old`, rouvrir Outlook (il sera reconstruit depuis le serveur). Ne jamais faire cela avec un **PST** (fichier local non resynchronisé).
4. Lancer une réparation Office si la lenteur persiste.

## Vérification

Ouverture d'Outlook en moins de 30 secondes et dossiers fluides une fois la synchronisation terminée.

## Escalader si

Lenteur aussi sur Outlook Web : problème côté service ou réseau (proxy, bande passante).
