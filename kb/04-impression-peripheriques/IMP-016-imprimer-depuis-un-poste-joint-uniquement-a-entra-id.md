---
id: IMP-016
titre: "Imprimer depuis un poste joint uniquement à Entra ID"
categorie: "Impression et périphériques > Imprimantes"
niveau: N2
faq: false
mots_cles: [Entra ID, Universal Print, serveur d'impression, poste cloud, Intune, Point and Print]
systemes: [Windows 11, Microsoft Entra ID, Intune, Universal Print]
references: ["https://learn.microsoft.com/universal-print/"]
maj: 2026-12
---

## Symptômes

Sur un poste joint seulement à Entra ID (sans domaine Active Directory), l'utilisateur ne peut pas ajouter les imprimantes du serveur d'impression, ou on lui demande des identifiants.

## Diagnostic

1. Le poste peut-il joindre le serveur d'impression par son nom complet (`\\srv-print.entreprise.local`) ?
2. L'authentification Kerberos vers le serveur fonctionne-t-elle (environnement hybride avec Kerberos cloud configuré) ?
3. Les restrictions **Point and Print** (installation de pilote réservée aux administrateurs) bloquent-elles l'ajout (IMP-007) ?

## Résolution

1. Option moderne : **Universal Print** (service cloud de Microsoft) : enregistrer les imprimantes (directement si compatibles, sinon via un connecteur), les partager, puis les déployer par Intune.
2. Option hybride : conserver le serveur d'impression, déployer les pilotes à l'avance par Intune, et ajouter les imprimantes par script ou par stratégie.
3. Fournir le nom complet du serveur et vérifier la résolution DNS interne (VPN si télétravail).

## Vérification

L'imprimante apparaît automatiquement et une page de test s'imprime sans demande d'identifiants.

## Escalader si

Volume d'impression important ou fonctions avancées (badge) : vérifier la compatibilité de la solution d'impression sécurisée avec les postes cloud.
