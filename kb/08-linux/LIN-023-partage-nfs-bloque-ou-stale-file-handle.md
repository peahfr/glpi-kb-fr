---
id: LIN-023
titre: "Partage NFS bloqué ou « Stale file handle »"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [NFS, Stale file handle, montage bloqué, df bloqué, showmount, umount -l, hard soft]
systemes: [Debian, Ubuntu, RHEL]
references: ["man nfs", "man showmount"]
maj: 2026-12
---

## Symptômes

`ls` ou `df` restent bloqués indéfiniment ; message `Stale file handle` ; processus en état `D` impossibles à tuer.

## Diagnostic

```bash
mount -t nfs,nfs4
showmount -e serveur-nfs          # NFSv3 ; pour NFSv4, tester le montage directement
rpcinfo -p serveur-nfs
dmesg -T | grep -i nfs            # "server not responding"
```

## Causes probables

- Serveur NFS indisponible ou réseau coupé (montage `hard` : les processus attendent indéfiniment, par conception).
- Export modifié/supprimé ou répertoire recréé sur le serveur (*stale file handle*).
- Pare-feu (2049/TCP pour NFSv4 ; plus de ports pour NFSv3).

## Résolution

1. Rétablir le serveur ou le réseau : les opérations reprennent seules en montage `hard`.
2. Démonter un montage figé :

```bash
umount -f /mnt/partage        # forcé
umount -l /mnt/partage        # "lazy" si le forcé échoue
mount /mnt/partage
```

3. Côté serveur après modification des exports : `exportfs -ra`.
4. Pour des montages non critiques, utiliser l'**automontage** systemd dans fstab pour éviter le blocage au démarrage :

```
serveur:/export /mnt/partage nfs4 defaults,_netdev,nofail,x-systemd.automount 0 0
```

## Vérification

`ls /mnt/partage` répond immédiatement.

## Escalader si

Blocages fréquents : problème de stabilité du serveur NFS ou du réseau de stockage.
