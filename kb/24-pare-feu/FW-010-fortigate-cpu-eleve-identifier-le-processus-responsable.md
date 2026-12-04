---
id: FW-010
titre: "FortiGate : CPU élevé, identifier le processus responsable"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, CPU élevé, diagnose sys top, ipsengine, wad, softirq, performance]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

L'utilisation CPU reste au-dessus de 80 %, les débits chutent, la latence augmente pour tous les utilisateurs.

## Diagnostic

```text
get system performance status
diagnose sys top 2 20
diagnose sys mpstat 2
```

- CPU **user** élevé : un processus applicatif (`ipsengine` pour l'IPS, `wad` pour les proxys, `httpsd` pour l'interface web, `miglogd` pour les journaux).
- CPU **system / softirq** élevé : trafic traité par le processeur principal au lieu des puces d'accélération (NP), souvent à cause d'une option qui désactive l'accélération.

## Résolution

1. `ipsengine` : limiter les signatures IPS aux systèmes réellement présents, éviter l'IPS sur les flux internes volumineux (sauvegardes).
2. `wad` : réduire l'inspection SSL profonde et les profils proxy.
3. `httpsd` : un tableau de bord ouvert avec beaucoup de widgets ou une supervision trop fréquente.
4. `miglogd` : volume de journaux trop élevé (journaliser les refus et les flux utiles, pas tout).
5. Softirq : vérifier que les règles volumineuses restent accélérées (pas de profils inutiles dessus).

## Vérification

Le CPU revient sous 60 % aux heures de pointe et les débits remontent.

## Escalader si

Un processus consomme sans raison apparente : capturer `diagnose sys top` sur plusieurs minutes et ouvrir un ticket éditeur (bug possible).
