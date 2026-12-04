---
id: ADS-022
titre: "DFS Namespaces : le chemin \\\\domaine\\partage ne répond plus"
categorie: "Windows Server et Active Directory > Serveur de fichiers"
niveau: N2
faq: false
mots_cles: [DFS, DFS-N, espace de noms, référence, dfsutil, partage domaine, DFS Namespace]
systemes: [Windows Server 2016 / 2019 / 2022 / 2025]
references: ["https://learn.microsoft.com/windows-server/storage/dfs-namespaces/dfs-overview"]
maj: 2026-12
---

## Symptômes

Les lecteurs mappés sur `\\entreprise.local\Partages\...` ne s'ouvrent plus ou sont très lents, alors que le serveur de fichiers est joignable par son nom direct.

## Diagnostic

1. Sur le poste : `dfsutil /pktinfo` (ou `dfsutil cache referral` selon la version) pour voir vers quelle cible la référence pointe.
2. Côté serveur :

```powershell
Get-DfsnRoot -Domain entreprise.local
Get-DfsnRootTarget -Path "\\entreprise.local\Partages"
Get-DfsnFolderTarget -Path "\\entreprise.local\Partages\Compta"
```

3. Service **Espace de noms DFS** (`Dfs`) démarré sur les serveurs d'espace de noms ?

## Causes probables

- Serveur d'espace de noms arrêté ou cible de dossier hors ligne.
- Cible pointant vers un ancien serveur supprimé.
- Le poste a mis en cache une référence vers un serveur d'un autre site (lenteur).
- Contrôleurs de domaine injoignables (les références de domaine passent par eux).

## Résolution

1. Démarrer le service ou remettre la cible en ligne ; supprimer les cibles obsolètes.
2. Vider le cache de références sur le poste : `dfsutil cache referral flush`.
3. Vérifier la configuration des sites Active Directory (sous-réseaux associés) pour que les postes reçoivent la cible la plus proche.

## Vérification

Le chemin DFS s'ouvre rapidement et `dfsutil /pktinfo` indique la bonne cible.

## Escalader si

Plusieurs cibles répliquées avec des contenus différents : problème DFS-R (ADS-012).
