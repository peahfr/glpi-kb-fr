---
id: ADS-010
titre: "Bureau à distance (RDS) : « aucun serveur de licences disponible »"
categorie: "Windows Server et Active Directory > Services Bureau à distance"
niveau: N2
faq: false
mots_cles: [RDS, licences RDS, serveur de licences, CAL RDS, période de grâce 120 jours, mode de licence]
systemes: [Windows Server 2016+]
references: ["Gestionnaire de licences des services Bureau à distance (licmgr.exe)", "Diagnostic des licences RD"]
maj: 2026-12
---

## Symptômes

« La session Bureau à distance a été déconnectée car aucun serveur de licences Bureau à distance n'est disponible pour fournir une licence », souvent ~120 jours après l'installation.

## Diagnostic

1. Sur l'hôte de session : Gestionnaire de serveur > Services Bureau à distance > **Diagnostic des licences RD** : serveur de licences configuré ? mode (Par utilisateur / Par périphérique) ? licences disponibles ?
2. Le serveur de licences est-il **activé** et contient-il des CAL ? (`licmgr.exe`)

## Causes probables

- Période de grâce de 120 jours expirée sans serveur de licences configuré.
- Mode de licence de l'hôte différent du type de CAL installées.
- Serveur de licences injoignable ou non membre du groupe « Serveurs de licences TS » du domaine.

## Résolution

1. Configurer le serveur et le mode (PowerShell admin sur l'hôte) :

```powershell
$ts = Get-WmiObject -Namespace root\cimv2\terminalservices -Class Win32_TerminalServiceSetting
$ts.ChangeMode(4)                         # 4 = Par utilisateur, 2 = Par périphérique
$ts.SetSpecifiedLicenseServerList("srv-lic.entreprise.local")
```

   Ou par GPO : Configuration ordinateur > Modèles d'administration > Composants Windows > Services Bureau à distance > Hôte de session > **Gestion des licences**.
2. Activer le serveur de licences et installer les CAL (`licmgr.exe`).
3. En mode Par utilisateur, ajouter le serveur de licences au groupe AD **Serveurs de licences Terminal Server**.

## Vérification

Le diagnostic des licences RD n'affiche plus d'avertissement et les utilisateurs se connectent.

## Escalader si

Besoin d'achat de CAL supplémentaires : validation budgétaire.
