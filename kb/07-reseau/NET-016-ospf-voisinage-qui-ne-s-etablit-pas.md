---
id: NET-016
titre: "OSPF : voisinage qui ne s'établit pas"
categorie: "Réseau > Routage dynamique"
niveau: N3
faq: false
mots_cles: [OSPF, voisinage, adjacency, EXSTART, INIT, area, hello dead, MTU mismatch, authentification OSPF]
systemes: [Cisco IOS, FortiGate, Juniper, FRRouting]
references: ["show ip ospf neighbor", "show ip ospf interface"]
maj: 2026-12
---

## Symptômes

Routes apprises par OSPF absentes ; `show ip ospf neighbor` vide ou bloqué dans un état intermédiaire.

## Diagnostic

```
show ip ospf neighbor
show ip ospf interface Gi0/1
debug ip ospf adj
```

| État bloqué | Cause probable |
|---|---|
| (aucun voisin) | Hello non reçus : interface passive, ACL, multicast 224.0.0.5 filtré, mauvais réseau |
| INIT | Hello reçu dans un seul sens |
| EXSTART / EXCHANGE | **MTU différent** entre les deux interfaces |
| 2-WAY | Normal entre deux non-DR sur un réseau broadcast |

Paramètres qui doivent être **identiques** des deux côtés : zone (*area*), masque du réseau, temporisateurs Hello/Dead, type de réseau, authentification, drapeau *stub*.

## Résolution

1. Aligner les paramètres divergents (zone, timers, authentification, type de réseau).
2. MTU : aligner les MTU (ou, en contournement, `ip ospf mtu-ignore`).
3. Retirer l'interface de la liste passive si elle doit former un voisinage (`no passive-interface Gi0/1`).
4. Autoriser OSPF (protocole IP 89) sur les filtres et pare-feu du chemin.
5. Router-ID unique sur chaque routeur.

## Vérification

Voisin en état **FULL** et routes OSPF présentes dans la table (`show ip route ospf`).

## Escalader si

Instabilité (voisinage qui monte et tombe) : lien physique ou charge CPU des routeurs.
