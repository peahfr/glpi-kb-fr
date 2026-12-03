---
id: POSTE-014
titre: "L'heure du PC est fausse ou décalée"
categorie: "Poste de travail Windows > Configuration"
niveau: N1
faq: false
mots_cles: [heure fausse, décalage horaire, w32tm, synchronisation heure, fuseau horaire, Kerberos]
systemes: [Windows 10/11]
references: ["w32tm /query /status"]
maj: 2026-12
---

## Symptômes

L'horloge du PC est décalée de quelques minutes ou d'une heure ; parfois erreurs de connexion ou de certificats (« la date et l'heure de votre ordinateur sont incorrectes »).

## Diagnostic

1. Décalage d'une heure exactement → fuseau horaire incorrect.
2. Décalage de quelques minutes → synchronisation défaillante (au-delà de **5 minutes**, l'authentification Kerberos au domaine échoue).
3. Vérifier la source de temps :

```cmd
w32tm /query /status
w32tm /query /source
```

   Sur un poste du domaine, la source doit être un contrôleur de domaine.

## Résolution

1. Fuseau : **Paramètres** > **Heure et langue** > **Date et heure** > fuseau « (UTC+01:00) Bruxelles, Copenhague, Madrid, Paris ».
2. Forcer la resynchronisation (invite admin) :

```cmd
net stop w32time
w32tm /unregister
w32tm /register
net start w32time
w32tm /resync /force
```

3. Poste hors domaine : `w32tm /config /manualpeerlist:"pool.ntp.org" /syncfromflags:manual /update`.

## Vérification

`w32tm /query /status` indique une dernière synchronisation récente et l'heure est juste.

## Escalader si

Plusieurs postes décalés en même temps : vérifier l'heure des contrôleurs de domaine (ADS-007).
