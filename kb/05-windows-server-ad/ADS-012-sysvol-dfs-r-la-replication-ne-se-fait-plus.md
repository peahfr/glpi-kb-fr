---
id: ADS-012
titre: "SYSVOL / DFS-R : la réplication ne se fait plus"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N3
faq: false
mots_cles: [SYSVOL, DFS-R, réplication SYSVOL, événement 2213, 4012, dfsrdiag, restauration non autoritaire, GPO différentes]
systemes: [Windows Server 2016+]
references: ["dfsrdiag backlog", "Événements DFS Replication 2213 / 4012"]
maj: 2026-12
---

## Symptômes

GPO ou scripts de connexion différents selon le DC ; avertissement dans la console GPMC (onglet État) ; événements DFS Replication **2213** (arrêt après arrêt sale) ou **4012** (déconnecté trop longtemps).

## Diagnostic

1. Observateur d'événements > Journaux des applications et services > **DFS Replication** sur chaque DC.
2. État :

```cmd
wmic /namespace:\\root\microsoftdfs path dfsrreplicatedfolderinfo get replicationgroupname,replicatedfoldername,state
```

   (`4` = normal, `2` = synchronisation initiale, `5` = erreur.)

## Résolution

- **Événement 2213** : reprendre la réplication avec la commande indiquée dans l'événement :

```cmd
wmic /namespace:\\root\microsoftdfs path dfsrVolumeConfig where volumeGuid="<GUID>" call ResumeReplication
```

- **Événement 4012 / DC désynchronisé depuis longtemps** : effectuer une **restauration non autoritaire** de SYSVOL sur le DC fautif (attribut `msDFSR-Enabled` à FALSE puis TRUE sur son objet `CN=SYSVOL Subscription`, avec `repadmin /syncall` et `dfsrdiag pollad` entre les étapes). Le DC récupère SYSVOL depuis un partenaire sain.
- Si **tous** les DC sont en erreur : restauration **autoritaire** depuis le DC le plus fiable (`msDFSR-Options = 1` sur ce DC) — opération à mener avec précaution.

## Vérification

Événement **4602** ou **4614** puis état 4 ; les fichiers SYSVOL sont identiques sur tous les DC.

## Escalader si

Domaine encore en réplication FRS (ancien) : migration vers DFS-R à planifier (`dfsrmig`).
