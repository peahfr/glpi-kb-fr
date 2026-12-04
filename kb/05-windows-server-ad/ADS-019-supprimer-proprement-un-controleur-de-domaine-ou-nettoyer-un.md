---
id: ADS-019
titre: "Supprimer proprement un contrôleur de domaine (ou nettoyer un contrôleur mort)"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N3
faq: false
mots_cles: [contrôleur de domaine, rétrogradation, metadata cleanup, ntdsutil, Uninstall-ADDSDomainController, DC mort]
systemes: [Windows Server 2016 / 2019 / 2022 / 2025, Active Directory]
references: ["https://learn.microsoft.com/windows-server/identity/ad-ds/deploy/ad-ds-metadata-cleanup"]
maj: 2026-12
---

## Symptômes

Un ancien contrôleur de domaine doit être retiré, ou un DC est définitivement perdu (panne matérielle, VM supprimée) et provoque des erreurs de réplication (ADS-001).

## Diagnostic

1. Rôles FSMO portés par ce DC : `netdom query fsmo` (ADS-005).
2. Rôles annexes : DNS, catalogue global, DHCP, autorité de certification, serveur de fichiers.
3. Le DC est-il encore joignable et en état de répliquer ?

## Résolution

**DC opérationnel (rétrogradation propre)** :
1. Transférer les rôles FSMO vers un autre DC.
2. Vérifier qu'un autre catalogue global et un autre DNS existent ; mettre à jour la configuration DHCP et les cartes réseau qui pointent vers ce DC.
3. Rétrograder : `Uninstall-ADDSDomainController` (ou l'assistant du Gestionnaire de serveur), puis retirer le serveur du domaine.

**DC mort** :
1. **Saisir** les rôles FSMO qu'il portait (`Move-ADDirectoryServerOperationMasterRole ... -Force`).
2. Supprimer son objet ordinateur dans l'unité *Domain Controllers* (console *Utilisateurs et ordinateurs Active Directory*) : l'assistant propose le nettoyage des métadonnées. Alternative : `ntdsutil` › `metadata cleanup`.
3. Supprimer l'objet serveur dans *Sites et services Active Directory*.
4. Nettoyer les enregistrements DNS restants (A, NS, SRV dans `_msdcs`).
5. Ne **jamais** remettre en ligne l'ancien DC après un nettoyage.

## Vérification

`repadmin /replsummary` sans erreur et `dcdiag /e /q` sans échec lié à l'ancien DC.

## Escalader si

Le DC mort était le seul DNS ou le seul catalogue global d'un site : reconstruire un DC sur ce site rapidement.
