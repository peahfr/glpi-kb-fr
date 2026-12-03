---
id: NET-018
titre: "Latence ou perte de paquets : localiser le maillon avec mtr"
categorie: "Réseau > Performances"
niveau: N2
faq: false
mots_cles: [latence, perte de paquets, mtr, WinMTR, pathping, jitter, lenteur réseau, ticket opérateur]
systemes: [Linux, Windows]
references: ["man mtr", "pathping"]
maj: 2026-12
---

## Symptômes

Applications distantes lentes, visioconférences hachées, coupures ponctuelles.

## Diagnostic

```bash
mtr -rwzbc 200 cible.exemple.fr        # rapport sur 200 paquets, avec noms et numéros d'AS
mtr -rwc 200 -T -P 443 cible.exemple.fr  # en TCP sur le port réel si l'ICMP est dépriorisé
```

Windows : `pathping cible.exemple.fr` ou WinMTR.

Lecture correcte :
- Une perte sur **un seul saut intermédiaire** qui ne se propage pas aux sauts suivants = le routeur limite simplement ses réponses ICMP, **ce n'est pas un problème**.
- Une perte ou une latence qui apparaît à un saut **et persiste jusqu'à la destination** = problème réel à partir de ce saut.
- Latence qui augmente brutalement sur un lien = congestion ou lien longue distance.

## Résolution

1. Problème dans le réseau local (premiers sauts) : vérifier les erreurs d'interface (`show interfaces` : CRC, erreurs d'entrée), la saturation des liens, le Wi-Fi (NET-012).
2. Problème chez l'opérateur : ouvrir un ticket avec les rapports `mtr` dans les **deux sens** si possible, horodatés.
3. Saturation du lien Internet : identifier les gros consommateurs (NetFlow/sFlow, tableau de bord du pare-feu) et mettre en place de la QoS.

## Vérification

`mtr` ne montre plus de perte persistante jusqu'à la destination et la latence est stable.

## Escalader si

Problème ponctuel non reproductible : mettre en place une sonde de mesure continue (SUP).
