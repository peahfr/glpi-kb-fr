---
id: IMP-004
titre: "L'imprimante sort des pages de caractères incohérents"
categorie: "Impression et périphériques > Imprimantes"
niveau: N1
faq: false
mots_cles: [caractères bizarres, pages illisibles, charabia, pilote PCL, PostScript, impression incohérente]
systemes: [Windows 10/11]
references: ["Propriétés de l'imprimante > Avancé > Pilote"]
maj: 2026-12
---

## Symptômes

L'imprimante sort des dizaines de pages remplies de symboles ou de code (`@PJL`, `%!PS`…).

## Diagnostic

1. Annuler immédiatement le travail sur l'imprimante (bouton Stop) et vider la file (IMP-002).
2. Le problème touche-t-il un seul poste ou tous ? Un seul document ou tous ?

## Causes probables

- Mauvais pilote : PostScript envoyé à une imprimante qui ne le gère pas, ou pilote d'un autre modèle.
- Pilote corrompu après une mise à jour.
- Document PDF endommagé (un seul fichier concerné).

## Résolution

1. Propriétés de l'imprimante > **Avancé** : vérifier que le pilote correspond exactement au modèle ; préférer le pilote **PCL6** ou **universel** du constructeur.
2. Supprimer l'imprimante, puis supprimer le pilote (**Paramètres du serveur d'impression** > onglet **Pilotes** > Supprimer), et la réinstaller.
3. Pour un PDF isolé : l'imprimer en tant qu'image (Acrobat > Imprimer > Options avancées > **Imprimer comme image**).

## Vérification

Une page de test puis le document s'impriment correctement.

## Escalader si

Plusieurs postes touchés via le serveur d'impression : le pilote du serveur doit être corrigé par le N2.
