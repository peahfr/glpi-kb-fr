---
id: SEC-024
titre: "Durcir les postes Windows : règles ASR et macros Office"
categorie: "Sécurité et réponse à incident > Postes et EDR"
niveau: N3
faq: false
mots_cles: [ASR, réduction de la surface d'attaque, macros Office, Defender, durcissement, Intune, GPO]
systemes: [Windows 10, Windows 11, Microsoft Defender Antivirus, Microsoft 365 Apps]
references: ["https://learn.microsoft.com/defender-endpoint/attack-surface-reduction-rules-reference"]
maj: 2026-12
---

## Symptômes

On souhaite réduire le risque d'infection par pièces jointes piégées (macros, scripts, exécutables lancés depuis Office ou la messagerie).

## Diagnostic

1. Antivirus utilisé : les règles **ASR** (réduction de la surface d'attaque) nécessitent Microsoft Defender Antivirus actif en protection temps réel.
2. Inventaire des usages légitimes de macros (fichiers financiers, outils internes).

## Résolution

1. **Macros** : bloquer les macros dans les fichiers venant d'Internet (comportement par défaut récent d'Office, à confirmer par stratégie), et n'autoriser que les macros signées ou les emplacements approuvés.
2. **Règles ASR** prioritaires, d'abord en mode **audit** pendant quelques semaines, puis en mode **bloquer** :
   - bloquer la création de processus enfants par les applications Office ;
   - bloquer le contenu exécutable provenant des clients de messagerie ;
   - bloquer le vol d'identifiants depuis `lsass.exe` ;
   - bloquer l'exécution de scripts potentiellement obscurcis.
3. Déployer par Intune (*Sécurité des points de terminaison › Réduction de la surface d'attaque*) ou par GPO.
4. Gérer les exclusions au cas par cas (SEC-019).

## Vérification

Les rapports ASR montrent les événements bloqués sans interruption des usages métier validés.

## Escalader si

Beaucoup de blocages légitimes en audit : revoir les processus métier concernés avant de passer en blocage.
