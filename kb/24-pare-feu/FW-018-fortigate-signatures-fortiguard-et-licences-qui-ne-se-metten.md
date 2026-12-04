---
id: FW-018
titre: "FortiGate : signatures FortiGuard et licences qui ne se mettent plus à jour"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, FortiGuard, licence, contrat, mise à jour signatures, antivirus, IPS, FDN]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://support.fortinet.com"]
maj: 2026-12
---

## Symptômes

Le tableau de bord indique des licences « expirées » ou « non joignables », les bases antivirus et IPS sont anciennes, le filtrage web renvoie des erreurs de notation.

## Diagnostic

```text
get system status
diagnose autoupdate versions
diagnose debug rating
execute ping service.fortiguard.net
```

- `autoupdate versions` : date de dernière mise à jour de chaque base et contrat.
- `debug rating` : serveurs FortiGuard joignables pour le filtrage web.

## Causes probables

- Contrat de support réellement expiré (vérifier sur le portail Fortinet Support).
- Résolution DNS en panne sur le FortiGate (`config system dns`).
- Flux sortant vers FortiGuard filtré en amont (proxy, autre pare-feu).
- Horloge de l'équipement fausse (NTP), qui fait échouer TLS.

## Résolution

1. Vérifier les contrats et la date sur le portail ; renouveler si nécessaire.
2. Corriger DNS et NTP (`config system ntp`).
3. Autoriser les flux sortants vers les services FortiGuard, puis forcer : `execute update-now`.

## Vérification

`diagnose autoupdate versions` affiche des dates du jour et le tableau de bord n'indique plus d'alerte de licence.

## Escalader si

Contrat valide mais toujours refusé : ouvrir un ticket Fortinet avec le numéro de série.
