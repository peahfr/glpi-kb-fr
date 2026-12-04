---
id: FW-020
titre: "FortiGate : les journaux n'arrivent plus sur FortiAnalyzer ou sur le syslog"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, FortiAnalyzer, syslog, journaux, logs, SIEM, journalisation]
systemes: [FortiGate, FortiAnalyzer, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

FortiAnalyzer ou le SIEM ne reçoit plus les journaux du FortiGate ; les rapports sont vides depuis une date précise.

## Diagnostic

```text
get log fortianalyzer setting
execute log fortianalyzer test-connectivity
get log syslogd setting
diagnose log test
```

- `test-connectivity` : état de l'enregistrement auprès de FortiAnalyzer et de l'envoi des journaux.
- `diagnose log test` : génère des journaux de test pour vérifier la chaîne de bout en bout.

## Causes probables

- Équipement non autorisé ou supprimé côté FortiAnalyzer (nouveau numéro de série après un remplacement RMA).
- Quota de stockage atteint côté FortiAnalyzer.
- Flux bloqué (TCP 514 pour FortiAnalyzer selon la configuration, UDP/TCP 514 ou TLS 6514 pour syslog).
- Journalisation désactivée sur les règles (`set logtraffic disable`).

## Résolution

1. Réautoriser l'équipement dans FortiAnalyzer (*Device Manager*).
2. Ajuster quotas et rétention.
3. Vérifier l'adresse source utilisée pour l'envoi (`set source-ip`) et les règles intermédiaires.
4. Activer la journalisation des règles utiles (au minimum les refus et les flux sensibles).

## Vérification

Les journaux de test apparaissent dans FortiAnalyzer ou le SIEM dans la minute.

## Escalader si

Exigence réglementaire de conservation : vérifier que la période sans journaux est documentée dans le registre des incidents (SEC-010).
