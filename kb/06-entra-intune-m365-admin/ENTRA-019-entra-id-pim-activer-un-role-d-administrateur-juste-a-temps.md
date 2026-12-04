---
id: ENTRA-019
titre: "Entra ID PIM : activer un rôle d'administrateur juste à temps"
categorie: "Microsoft 365, Entra ID et Intune (administration) > Entra ID"
niveau: N2
faq: false
mots_cles: [PIM, Privileged Identity Management, rôle éligible, activation, juste à temps, administrateur général]
systemes: [Microsoft Entra ID P2, Microsoft Entra ID Governance]
references: ["https://learn.microsoft.com/entra/id-governance/privileged-identity-management/pim-how-to-activate-role"]
maj: 2026-12
---

## Symptômes

Un administrateur n'a plus accès à une fonction d'administration (Exchange, Intune, utilisateurs) : son rôle est « éligible » et non « actif ».

## Diagnostic

Avec PIM (licence Entra ID P2 ou Entra ID Governance), les rôles d'administration ne sont pas attribués en permanence : il faut les **activer** pour une durée limitée, avec une justification, parfois une approbation et une double authentification.

## Résolution

1. Portail Entra › *Identity Governance* › *Privileged Identity Management* › *Mes rôles* › onglet *Éligible*.
2. Cliquer sur **Activer** pour le rôle voulu, indiquer la durée, la justification (numéro de ticket), valider la double authentification.
3. Si une approbation est requise, attendre la validation de l'approbateur.
4. Se déconnecter et se reconnecter au portail d'administration pour que le rôle soit pris en compte.
5. Préférer le rôle le moins puissant qui permet l'action (administrateur Exchange plutôt qu'administrateur général).

## Vérification

Le rôle apparaît dans l'onglet *Rôles actifs* et l'action d'administration fonctionne.

## Escalader si

Aucun administrateur ne peut plus activer de rôle : utiliser le compte de secours (*break glass*), conservé hors PIM dans un coffre (SEC-023).
