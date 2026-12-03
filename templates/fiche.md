---
id: PREFIXE-000
titre: "Titre de la fiche"
categorie: "Catégorie racine > Sous-catégorie"
niveau: N2            # N1 = support utilisateurs, N2 = admin système/réseau, N3 = expertise / DevOps
faq: false            # true = visible des utilisateurs dans la FAQ GLPI (rédiger alors pour un non-technicien)
mots_cles: [mot1, mot2, message d'erreur exact]
systemes: [Debian 12, Ubuntu 24.04]
references:
  - "man systemctl"
  - https://exemple.org/documentation-officielle
maj: AAAA-MM
---

## Symptômes

Ce que voit l'utilisateur ou le technicien. Recopier les **messages d'erreur exacts** : c'est ce que l'IA et la recherche GLPI vont faire correspondre.

## Diagnostic

1. Première vérification, la plus rapide.
2. Commande à lancer :

```bash
commande --option
```

## Causes probables

- Cause la plus fréquente.
- Cause moins fréquente.

## Résolution

1. Étape de correction.
2. Étape suivante.

## Vérification

Comment confirmer que c'est réglé.

## Escalader si

Quand passer au niveau supérieur, et quelles informations joindre au ticket.
