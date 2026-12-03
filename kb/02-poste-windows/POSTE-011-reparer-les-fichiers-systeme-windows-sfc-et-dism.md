---
id: POSTE-011
titre: "Réparer les fichiers système Windows (SFC et DISM)"
categorie: "Poste de travail Windows > Stabilité"
niveau: N2
faq: false
mots_cles: [sfc /scannow, DISM, RestoreHealth, fichiers système corrompus, réparation Windows, CBS.log]
systemes: [Windows 10/11, Windows Server 2016+]
references: ["C:\\Windows\\Logs\\CBS\\CBS.log", "C:\\Windows\\Logs\\DISM\\dism.log"]
maj: 2026-12
---

## Symptômes

Comportements anormaux après une coupure ou une mise à jour ratée : menus qui ne s'ouvrent pas, applications intégrées qui plantent, mises à jour en échec, erreurs sur des DLL système.

## Diagnostic

Lancer une invite de commandes **en administrateur** et vérifier d'abord l'image système, puis les fichiers.

## Résolution

1. Réparer l'image système (le magasin de composants) — connexion Internet ou WSUS requise :

```cmd
DISM /Online /Cleanup-Image /ScanHealth
DISM /Online /Cleanup-Image /RestoreHealth
```

2. Puis réparer les fichiers système à partir de cette image :

```cmd
sfc /scannow
```

3. Redémarrer, puis relancer `sfc /scannow` jusqu'à obtenir « La protection des ressources Windows n'a trouvé aucune violation d'intégrité ».
4. Si DISM échoue faute de source (poste sans accès Windows Update) : monter un ISO de la **même version** de Windows et utiliser `DISM /Online /Cleanup-Image /RestoreHealth /Source:wim:D:\sources\install.wim:1 /LimitAccess`.
5. Si le système ne démarre plus : depuis WinRE, `sfc /scannow /offbootdir=C:\ /offwindir=C:\Windows`.

## Vérification

`sfc /scannow` ne signale plus d'erreur et le symptôme initial a disparu.

## Escalader si

Corruptions qui reviennent : suspecter le disque (`chkdsk C: /scan`, état SMART) ; prévoir une réinstallation si nécessaire.
