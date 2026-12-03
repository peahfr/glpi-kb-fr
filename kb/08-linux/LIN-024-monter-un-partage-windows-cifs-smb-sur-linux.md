---
id: LIN-024
titre: "Monter un partage Windows (CIFS/SMB) sur Linux"
categorie: "Linux > Stockage"
niveau: N2
faq: false
mots_cles: [CIFS, SMB, mount.cifs, partage Windows, credentials, vers=3.0, mount error 13]
systemes: [Debian, Ubuntu, RHEL]
references: ["man mount.cifs"]
maj: 2026-12
---

## Symptômes

Besoin d'accéder à un partage Windows depuis un serveur Linux, ou erreurs `mount error(13): Permission denied`, `mount error(95): Operation not supported`.

## Diagnostic

```bash
apt install cifs-utils            # ou dnf install cifs-utils
smbclient -L //srv-fichiers -U 'DOMAINE\svc_linux'   # paquet smbclient
dmesg | tail                      # détail de l'erreur cifs
```

- Erreur 13 → identifiants, domaine ou droits.
- Erreur 95 / 112 → version SMB (le serveur refuse SMB1).

## Résolution

1. Fichier d'identifiants protégé `/root/.smb-fichiers` (`chmod 600`) :

```
username=svc_linux
password=MotDePasse
domain=ENTREPRISE
```

2. Montage permanent dans `/etc/fstab` :

```
//srv-fichiers/partage  /mnt/partage  cifs  credentials=/root/.smb-fichiers,vers=3.1.1,uid=www-data,gid=www-data,file_mode=0640,dir_mode=0750,_netdev,nofail  0  0
```

3. `mount -a` pour tester.
4. Préférer un compte de service dédié avec des droits limités au partage.

## Vérification

`df -h /mnt/partage` et une écriture test fonctionnent ; le montage revient après redémarrage.

## Escalader si

Le serveur exige le chiffrement ou Kerberos : ajouter `seal` ou `sec=krb5` et un ticket Kerberos (N3).
