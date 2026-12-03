---
id: VIRT-007
titre: "Veeam : un job de sauvegarde échoue (VSS, instantané, espace)"
categorie: "Virtualisation et sauvegarde > Veeam"
niveau: N2
faq: false
mots_cles: [Veeam, job échoué, VSS, vssadmin list writers, instantané, référentiel plein, Failed to create snapshot]
systemes: [Veeam Backup & Replication 12+, Windows Server, VMware, Hyper-V]
references: ["vssadmin list writers", "Journaux Veeam : C:\\ProgramData\\Veeam\\Backup"]
maj: 2026-12
---

## Symptômes

Rapport Veeam en *Failed* ou *Warning* : « Failed to prepare guest for hot backup », « Failed to create VM snapshot », « Not enough storage space ».

## Diagnostic

1. Lire le message exact dans la session du job (Historique > le job > la VM en échec).
2. **VSS (traitement applicatif)** : dans la VM Windows, `vssadmin list writers` — un writer en état autre que *Stable / No error* (SQL, Exchange, AD) indique le coupable.
3. **Instantané hyperviseur** : espace sur le datastore, instantanés existants (VIRT-004, VIRT-006).
4. **Référentiel** : espace libre, chaînes de restauration trop longues.
5. **Identifiants** du traitement invité expirés ou modifiés.

## Résolution

1. Writer VSS en échec : redémarrer le service associé (ex. *SQL Server VSS Writer*) ou, si besoin, la VM ; mettre à jour les VMware Tools / services d'intégration.
2. Mettre à jour le mot de passe du compte de traitement invité dans Veeam (gestionnaire d'identifiants).
3. Libérer de l'espace sur le référentiel (rétention, suppression de chaînes inutiles) ou l'étendre (SOBR).
4. Supprimer les instantanés orphelins puis relancer le job (**Retry**).
5. Erreur persistante : consulter les journaux du job (`C:\ProgramData\Veeam\Backup\<job>`) ou la base de connaissances Veeam avec le message exact.

## Vérification

La relance du job se termine en *Success*.

## Escalader si

Plusieurs jours sans sauvegarde réussie sur un serveur critique : incident prioritaire, envisager une sauvegarde manuelle immédiate.
