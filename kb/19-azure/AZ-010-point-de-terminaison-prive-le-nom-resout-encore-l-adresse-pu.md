---
id: AZ-010
titre: "Point de terminaison privé : le nom résout encore l'adresse publique"
categorie: "Microsoft Azure > Réseau"
niveau: N3
faq: false
mots_cles: [Private Endpoint, point de terminaison privé, privatelink, zone DNS privée, résolution DNS Azure, DNS Private Resolver, 168.63.129.16]
systemes: [Azure Private Link, Azure DNS]
references: ["Zones DNS privées privatelink.*", "Azure DNS Private Resolver"]
maj: 2026-12
---

## Symptômes

Un compte de stockage, une base SQL ou un Key Vault avec point de terminaison privé reste injoignable (accès public désactivé), car `nslookup stapp.blob.core.windows.net` renvoie l'adresse **publique** au lieu de l'adresse privée.

## Diagnostic

```bash
nslookup stapp.blob.core.windows.net            # depuis la machine cliente (VM Azure ou poste sur site)
```

Résultat attendu : `stapp.privatelink.blob.core.windows.net` → `10.x.x.x`. La résolution privée nécessite :
- une **zone DNS privée** (`privatelink.blob.core.windows.net`, etc.) contenant l'enregistrement ;
- cette zone **liée** au réseau virtuel du client ;
- un client qui utilise le DNS Azure (`168.63.129.16`) ou un résolveur qui y redirige.

## Résolution

1. Créer/associer la zone DNS privée au point de terminaison (*groupe de zones DNS* du Private Endpoint) et lier la zone aux VNet clients (y compris les VNet en étoile/hub).
2. **Clients sur site** : les DNS internes (AD) doivent rediriger les zones `privatelink.*` (ou le domaine public du service) vers un **Azure DNS Private Resolver** (point de terminaison entrant) dans le hub — pas directement vers `168.63.129.16`, joignable seulement depuis Azure.
3. Ne pas créer de fausse zone `blob.core.windows.net` dans l'AD (casse l'accès à tous les autres comptes de stockage).
4. Vider les caches DNS après correction.

## Vérification

`nslookup` renvoie l'adresse privée depuis chaque type de client, et la connexion fonctionne.

## Escalader si

Architecture hub-and-spoke multi-abonnements : centraliser les zones DNS privées dans le hub (gouvernance réseau).
