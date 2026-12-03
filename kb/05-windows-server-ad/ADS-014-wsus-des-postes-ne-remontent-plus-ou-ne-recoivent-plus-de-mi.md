---
id: ADS-014
titre: "WSUS : des postes ne remontent plus ou ne reçoivent plus de mises à jour"
categorie: "Windows Server et Active Directory > Mises à jour"
niveau: N2
faq: false
mots_cles: [WSUS, clients ne remontent pas, wuauclt, usoclient, SUSDB, nettoyage WSUS, GPO WindowsUpdate]
systemes: [Windows Server 2016+, Windows 10/11]
references: ["Invoke-WsusServerCleanup", "Get-WindowsUpdateLog"]
maj: 2026-12
---

## Symptômes

Dans la console WSUS, des postes n'ont pas signalé leur état depuis longtemps, ou la console elle-même est très lente / plante.

## Diagnostic

1. Sur un poste : `reg query HKLM\SOFTWARE\Policies\Microsoft\Windows\WindowsUpdate` (WUServer et WUStatusServer corrects ?), puis `Get-WindowsUpdateLog` pour les erreurs de connexion.
2. Tester l'URL : `Test-NetConnection srv-wsus -Port 8530` (8531 en HTTPS).
3. Console lente : base SUSDB jamais nettoyée, pool IIS **WsusPool** arrêté (mémoire insuffisante).

## Causes probables

- GPO ne s'appliquant plus aux postes concernés (ADS-002).
- Pool IIS WsusPool tombé en saturation mémoire.
- Postes clonés avec le même SusClientId (ils s'écrasent mutuellement dans la console).

## Résolution

1. Pool IIS : augmenter la limite de mémoire privée (ex. 4-8 Go) et redémarrer le pool.
2. Nettoyage régulier :

```powershell
Invoke-WsusServerCleanup -CleanupObsoleteUpdates -CleanupUnneededContentFiles -CompressUpdates -DeclineExpiredUpdates -DeclineSupersededUpdates
```

3. Postes clonés : supprimer `SusClientId` et `SusClientIdValidation` dans `HKLM\SOFTWARE\Microsoft\Windows\CurrentVersion\WindowsUpdate`, redémarrer `wuauserv`.
4. Forcer la détection sur un poste : `usoclient StartScan`.

## Vérification

Les postes remontent dans la console avec une date de dernier rapport récente.

## Escalader si

Volume de postes en télétravail important : envisager Windows Update for Business / Intune (ENTRA-004).
