---
id: LIN-007
titre: "Ajouter un disque et le monter de façon permanente (fstab)"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [fstab, monter disque, UUID, blkid, mkfs, emergency mode, nofail, mount -a]
systemes: [Debian, Ubuntu, RHEL]
references: ["man fstab", "man blkid"]
maj: 2026-12
---

## Symptômes

Un nouveau disque doit être utilisé, ou le serveur démarre en **mode d'urgence** (« You are in emergency mode ») après une modification de `/etc/fstab`.

## Diagnostic

```bash
lsblk
blkid
```

## Résolution

1. Partitionner et formater le nouveau disque :

```bash
parted -s /dev/sdb mklabel gpt mkpart primary 0% 100%
mkfs.ext4 -L data /dev/sdb1          # ou mkfs.xfs
mkdir -p /data
```

2. Ajouter dans `/etc/fstab` **par UUID** (les noms `/dev/sdX` peuvent changer au redémarrage) :

```
UUID=<uuid-de-blkid>  /data  ext4  defaults,nofail  0  2
```

   `nofail` évite le blocage du démarrage si le disque est absent (indispensable pour les disques réseau/USB).
3. Tester **avant de redémarrer** : `systemctl daemon-reload && mount -a && df -h /data`. Une erreur ici = une erreur au boot.

**Serveur bloqué en mode d'urgence :** saisir le mot de passe root, `mount -o remount,rw /`, corriger ou commenter la ligne fautive dans `/etc/fstab`, puis `reboot`. Sans mot de passe root : ajouter `systemd.unit=emergency.target` ou passer par un média de secours (LIN-022).

## Vérification

Après redémarrage, `findmnt /data` affiche le montage.

## Escalader si

Disque non détecté par `lsblk` : vérifier côté hyperviseur ou matériel.
