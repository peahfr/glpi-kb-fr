---
id: NET-042
titre: "Coupure de la liaison Internet ou fibre : diagnostic avant d'appeler l'opérateur"
categorie: "Réseau > Accès Internet"
niveau: N2
faq: false
mots_cles: [coupure internet, fibre, opérateur, box, ONT, LOS, panne lien, ticket opérateur]
systemes: [Routeur opérateur, ONT, pare-feu]
references: ["https://www.arcep.fr"]
maj: 2026-12
---

## Symptômes

Plus aucun accès Internet sur un site : messagerie cloud, Teams et sites web injoignables pour tous les utilisateurs.

## Diagnostic

1. **Périmètre** : tout le site, ou certains services seulement ? Les autres sites sont-ils touchés ?
2. **Équipement opérateur** : voyants du routeur ou du boîtier optique (ONT). Un voyant `LOS` rouge ou clignotant signale une perte du signal optique.
3. **Pare-feu** : état de l'interface WAN (adresse obtenue, passerelle joignable). Depuis le pare-feu, `ping` de la passerelle opérateur, puis d'une adresse publique (par exemple un résolveur DNS public), puis d'un nom de domaine.
4. Page d'état ou incidents de l'opérateur.

## Causes probables

- Coupure physique (travaux, fibre arrachée), panne opérateur.
- Boîtier opérateur figé ou alimentation coupée.
- Panne DNS seule (les IP répondent, les noms non).
- Bascule de secours (4G/5G, second lien) qui ne s'est pas faite (FW-015).

## Résolution

1. Redémarrer le boîtier opérateur (une seule fois, en notant l'heure).
2. Vérifier câbles et jarretière optique (sans regarder dans la fibre).
3. Si la panne persiste, ouvrir un ticket opérateur avec : référence de l'accès, adresse du site, heure de début, voyants, tests effectués et leur résultat.
4. Informer les utilisateurs et activer le lien de secours si disponible.

## Vérification

Le pare-feu joint à nouveau Internet et les services cloud fonctionnent.

## Escalader si

La coupure dépasse le délai de rétablissement garanti par le contrat (GTR) : relancer l'opérateur et informer la direction.
