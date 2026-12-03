---
id: AWS-013
titre: "Route 53 : un nom ne se résout pas comme prévu (zones publiques et privées)"
categorie: "Amazon Web Services > Réseau et DNS"
niveau: N3
faq: false
mots_cles: [Route 53, zone hébergée privée, résolution DNS AWS, Resolver, enableDnsSupport, délégation NS, split-horizon, inbound endpoint]
systemes: [Amazon Route 53, Amazon VPC]
references: ["aws route53 test-dns-answer", "Route 53 Resolver endpoints"]
maj: 2026-12
---

## Symptômes

Un nom renvoie `NXDOMAIN` ou une mauvaise adresse ; un enregistrement d'une zone privée n'est pas visible depuis une instance ou depuis le réseau sur site.

## Diagnostic

```bash
dig +short app.entreprise.fr                     # depuis le client concerné
aws route53 test-dns-answer --hosted-zone-id Z123 --record-name app.entreprise.fr --record-type A
dig NS entreprise.fr +short                      # délégation correcte vers les serveurs Route 53 ?
```

- **Zone publique** : les serveurs NS déclarés chez le registraire correspondent-ils à ceux de la zone Route 53 ?
- **Zone privée** : est-elle **associée** au VPC du client ? Le VPC a-t-il `enableDnsSupport` et `enableDnsHostnames` activés ?
- Clients **sur site** : ils ne voient les zones privées que via un **point de terminaison entrant** du Route 53 Resolver vers lequel le DNS interne redirige.

## Résolution

1. Corriger la délégation NS chez le registraire (zone publique).
2. Associer la zone privée aux VPC concernés (y compris d'autres comptes, avec autorisation d'association).
3. Sur site → AWS : redirection conditionnelle des DNS internes vers le point de terminaison **entrant** ; AWS → sur site : règle de transfert Resolver via un point de terminaison **sortant**.
4. Même nom en public et en privé (*split-horizon*) : la zone privée l'emporte dans les VPC associés ; vérifier qu'elle contient tous les enregistrements nécessaires.

## Vérification

`dig` renvoie la réponse attendue depuis chaque type de client.

## Escalader si

Architecture DNS hybride multi-comptes : centraliser avec Resolver et le partage de règles (RAM).
