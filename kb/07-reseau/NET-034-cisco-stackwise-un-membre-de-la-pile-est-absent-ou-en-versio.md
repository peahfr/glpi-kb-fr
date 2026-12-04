---
id: NET-034
titre: "Cisco StackWise : un membre de la pile est absent ou en version différente"
categorie: "Réseau > Cisco IOS / IOS-XE"
niveau: N3
faq: false
mots_cles: [Cisco, StackWise, pile, stack, V-Mismatch, membre absent, câble de pile]
systemes: [Cisco Catalyst 9200 / 9300, IOS-XE 17.x]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Un commutateur de la pile n'apparaît plus, ses ports ne fonctionnent pas, ou un nouveau membre ajouté ne rejoint pas la pile.

## Diagnostic

```text
show switch
show switch stack-ports
show switch detail
show logging | include STACK
```

États fréquents : `Ready` (normal), `V-Mismatch` (version logicielle différente), `Removed`, `Provisioned` (configuré mais absent).

## Causes probables

- Câble de pile mal enfoncé ou défectueux (anneau ouvert).
- Nouveau membre avec une version d'IOS-XE différente.
- Numéro de membre déjà utilisé.
- Licence différente entre les membres.

## Résolution

1. Vérifier et ré-enficher les câbles de pile ; contrôler l'anneau avec `show switch stack-ports`.
2. `V-Mismatch` : activer la mise à niveau automatique (`software auto-upgrade enable`) ou mettre à jour le membre manuellement (NET-031).
3. Renuméroter si besoin : `switch <actuel> renumber <nouveau>` puis redémarrer le membre.
4. Aligner les niveaux de licence.

## Vérification

Tous les membres sont `Ready` et l'anneau de pile est complet.

## Escalader si

Un membre redémarre en boucle ou reste absent avec des câbles neufs : défaut matériel probable, ticket TAC / RMA.
