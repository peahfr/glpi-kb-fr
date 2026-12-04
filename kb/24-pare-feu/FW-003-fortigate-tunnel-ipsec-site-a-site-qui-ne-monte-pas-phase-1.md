---
id: FW-003
titre: "FortiGate : tunnel IPsec site à site qui ne monte pas (phase 1 ou phase 2)"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N3
faq: false
mots_cles: [FortiGate, IPsec, phase 1, phase 2, no SA proposal chosen, IKE, VPN site à site, sélecteurs]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Le tunnel vers un site distant ou un partenaire reste *down*, ou monte mais aucun trafic ne passe.

## Diagnostic

```text
get vpn ipsec tunnel summary
diagnose vpn ike gateway list name VPN-SITE-B
diagnose vpn tunnel list name VPN-SITE-B
```

Debug IKE limité au pair distant (la syntaxe du filtre dépend de la version) :

```text
diagnose vpn ike log filter rem-addr4 203.0.113.10     # FortiOS 7.4 et suivants
diagnose vpn ike log-filter dst-addr4 203.0.113.10     # versions antérieures
diagnose debug application ike -1
diagnose debug enable
```

## Causes probables

| Message | Cause |
|---|---|
| `no SA proposal chosen` | algorithmes (chiffrement, intégrité, groupe DH) différents entre les deux pairs |
| `probable pre-shared secret mismatch` | clé prépartagée différente |
| `no matching phase2` / `TS_UNACCEPTABLE` | sélecteurs de phase 2 (réseaux locaux/distants) non symétriques |
| aucune réponse du pair | UDP 500/4500 filtré en amont, mauvaise IP publique |
| tunnel *up*, pas de trafic | route statique ou règle de pare-feu manquante vers l'interface du tunnel |

## Résolution

1. Comparer avec le partenaire, paramètre par paramètre : version IKE, propositions phase 1 et 2, durée de vie, PFS, sélecteurs.
2. Ajouter la **route statique** vers le réseau distant via l'interface tunnel, et une route *blackhole* de distance plus élevée pour éviter la fuite en clair quand le tunnel tombe.
3. Créer les **deux règles** (LAN → tunnel et tunnel → LAN), sans NAT.
4. Forcer la négociation : `diagnose vpn tunnel up <phase2> <phase1>`.

## Vérification

`get vpn ipsec tunnel summary` affiche `selectors(total,up): 1/1` et des compteurs rx/tx qui augmentent ; un ping vers le réseau distant répond.

## Escalader si

Le tunnel tombe régulièrement : vérifier DPD, durée de vie des SA et MTU (NET-008), puis ouvrir un ticket avec les deux debugs IKE.
