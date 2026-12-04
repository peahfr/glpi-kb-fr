---
id: FW-031
titre: "Palo Alto : vérifier quelle règle s'applique à un flux (test security-policy-match)"
categorie: "Pare-feu > Palo Alto Networks"
niveau: N2
faq: false
mots_cles: [Palo Alto, PAN-OS, test security-policy-match, traffic log, règle de sécurité, flux bloqué]
systemes: [Palo Alto PAN-OS 10.x / 11.x]
references: ["https://docs.paloaltonetworks.com"]
maj: 2026-12
---

## Symptômes

Un flux semble bloqué par le pare-feu Palo Alto, ou passe par une règle inattendue.

## Diagnostic

1. Interface web : *Monitor › Logs › Traffic*, filtre par exemple `( addr.src in 10.0.30.25 ) and ( port.dst eq 1433 )`. Colonnes utiles : règle, action, application, motif de fin de session.
2. CLI : simuler la décision de la politique :

```text
test security-policy-match from trust to dmz source 10.0.30.25 destination 10.0.40.10 protocol 6 destination-port 1433
```

3. Sessions actives : `show session all filter source 10.0.30.25`.

## Causes probables

- Le flux tombe sur `interzone-default` (refus par défaut, non journalisé tant que la journalisation n'est pas activée sur cette règle).
- Règle basée sur l'**application** : le flux est identifié comme une autre application, ou reste `incomplete` (FW-035).
- Zone source ou destination différente de celle supposée (routage).

## Résolution

1. Ajouter ou corriger la règle (zones, adresses, application, service `application-default`).
2. Activer la journalisation de fin de session sur `interzone-default` pour voir les refus.
3. Valider et **commit** (FW-034).

## Vérification

`test security-policy-match` renvoie la règle attendue et le journal de trafic affiche `allow`.

## Escalader si

Le flux est autorisé mais coupé par un profil de sécurité (vulnérabilité, antivirus) : analyse par l'équipe sécurité avant exception.
