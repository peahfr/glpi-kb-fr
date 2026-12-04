---
id: FW-023
titre: "Cisco ASA : une règle NAT ne s'applique pas"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco ASA, NAT, object NAT, twice NAT, show nat detail, xlate, identity NAT]
systemes: [Cisco ASA 9.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un serveur publié n'est pas joignable depuis Internet, ou un tunnel VPN ne fait pas passer le trafic parce qu'il est traduit à tort.

## Diagnostic

```text
show nat detail
show xlate
packet-tracer input outside tcp 198.51.100.7 40000 203.0.113.20 443 detailed
```

- `show nat detail` : les règles par section (1 : *twice NAT* manuel, 2 : *object NAT*, 3 : *twice NAT after-auto*) et leurs compteurs `translate_hits` / `untranslate_hits`.
- La première règle qui correspond dans l'ordre des sections est appliquée.

## Causes probables

- Une règle de la section 1 plus large (NAT dynamique « any ») capture le trafic avant la règle voulue.
- Exemption NAT manquante pour le VPN : le trafic vers le site distant est traduit vers l'IP publique.
- Interfaces `(inside,outside)` inversées.

## Résolution

Publication d'un serveur (object NAT) :

```text
object network SRV-WEB
 host 10.0.40.10
 nat (dmz,outside) static 203.0.113.20 service tcp 443 443
```

Exemption pour un VPN (identity NAT) :

```text
nat (inside,outside) source static LAN-SIEGE LAN-SIEGE destination static LAN-SITE-B LAN-SITE-B no-proxy-arp route-lookup
```

Puis ACL sur `outside` vers l'**adresse réelle** `10.0.40.10`.

## Vérification

`packet-tracer` affiche la phase NAT attendue et les compteurs de la règle augmentent.

## Escalader si

Configuration NAT très chargée et ordre incertain : documenter les règles existantes avant toute modification et passer par une demande de changement.
