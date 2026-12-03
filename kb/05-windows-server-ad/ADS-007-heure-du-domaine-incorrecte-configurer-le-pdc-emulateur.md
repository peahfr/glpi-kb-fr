---
id: ADS-007
titre: "Heure du domaine incorrecte : configurer le PDC émulateur"
categorie: "Windows Server et Active Directory > Contrôleurs de domaine"
niveau: N2
faq: false
mots_cles: [heure domaine, NTP, PDC émulateur, w32tm, décalage horaire, Kerberos 5 minutes, hyperviseur synchronisation]
systemes: [Windows Server 2016+]
references: ["w32tm /monitor", "w32tm /query /configuration"]
maj: 2026-12
---

## Symptômes

Postes ou serveurs décalés, échecs Kerberos (au-delà de 5 minutes d'écart), erreurs de réplication, certificats « pas encore valides ».

## Diagnostic

```cmd
w32tm /monitor                  :: écarts entre DC
w32tm /query /source            :: source de chaque machine
w32tm /query /configuration
```

La hiérarchie attendue : postes et serveurs → DC → **PDC émulateur du domaine racine** → source NTP externe.

## Causes probables

- PDC émulateur réglé sur l'horloge locale (« Local CMOS Clock ») ou sur l'hôte de virtualisation.
- DC virtuel synchronisé par l'hyperviseur (intégration Hyper-V/VMware) qui écrase le NTP.
- Rôle PDC déplacé sans reconfiguration de la source.

## Résolution

Sur le **PDC émulateur** :

```cmd
w32tm /config /manualpeerlist:"0.fr.pool.ntp.org,0x8 1.fr.pool.ntp.org,0x8" /syncfromflags:manual /reliable:yes /update
net stop w32time && net start w32time
w32tm /resync /rediscover
```

Sur les **autres DC** : `w32tm /config /syncfromflags:domhier /update`.

DC virtuels : désactiver la synchronisation de l'heure par l'hyperviseur (Hyper-V : service d'intégration *Synchronisation date/heure* ; VMware : option *Synchronize guest time with host* et désactivation des synchronisations ponctuelles).

## Vérification

`w32tm /monitor` montre des écarts inférieurs à la seconde.

## Escalader si

Le site n'a pas d'accès NTP sortant : prévoir une source interne (appliance NTP / GPS ou serveur NTP du pare-feu).
