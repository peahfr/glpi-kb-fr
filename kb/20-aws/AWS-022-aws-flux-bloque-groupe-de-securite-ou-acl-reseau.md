---
id: AWS-022
titre: "AWS : flux bloqué, groupe de sécurité ou ACL réseau ?"
categorie: "Amazon Web Services > Réseau AWS"
niveau: N2
faq: false
mots_cles: [Security Group, NACL, ACL réseau, stateful, stateless, ports éphémères, Reachability Analyzer, flow logs]
systemes: [Amazon VPC, Amazon EC2]
references: ["https://docs.aws.amazon.com/vpc/latest/userguide/infrastructure-security.html", "https://docs.aws.amazon.com/vpc/latest/reachability/what-is-reachability-analyzer.html"]
maj: 2026-12
---

## Symptômes

Une instance n'est pas joignable sur un port depuis une autre instance ou depuis le site, malgré une règle de groupe de sécurité qui semble correcte.

## Diagnostic

- **Groupe de sécurité** : appliqué à l'interface réseau, **avec état** (*stateful*) : la réponse est automatiquement autorisée.
- **ACL réseau (NACL)** : appliquée au sous-réseau, **sans état** (*stateless*) : il faut autoriser l'aller **et** le retour, y compris les **ports éphémères** (1024-65535) pour les réponses.
- **VPC Reachability Analyzer** : analyse le chemin entre une source et une destination et indique le composant qui bloque.
- **VPC Flow Logs** : `REJECT` sur l'interface concernée.

## Résolution

1. Groupe de sécurité de la destination : règle entrante sur le port, depuis le groupe de sécurité ou le bloc CIDR de la source.
2. NACL : règles entrantes et sortantes, dans l'ordre des numéros, avec les ports éphémères pour le retour.
3. Vérifier aussi : table de routage, pare-feu du système invité, service à l'écoute (AWS-001).

## Vérification

Reachability Analyzer indique un chemin accessible et la connexion fonctionne.

## Escalader si

Règles NACL complexes héritées : les simplifier (laisser les NACL permissives et filtrer par groupes de sécurité) après validation sécurité.
