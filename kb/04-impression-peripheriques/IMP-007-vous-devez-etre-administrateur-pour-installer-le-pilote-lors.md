---
id: IMP-007
titre: "« Vous devez être administrateur pour installer le pilote » lors de l'ajout d'une imprimante"
categorie: "Impression et périphériques > Imprimantes"
niveau: N2
faq: false
mots_cles: [Point and Print, PrintNightmare, RestrictDriverInstallationToAdministrators, droits admin imprimante, pilote imprimante]
systemes: [Windows 10/11, Windows Server]
references: ["KB5005652 (comportement Point and Print)", "GPO Package Point and Print – Serveurs approuvés"]
maj: 2026-12
---

## Symptômes

L'utilisateur qui ajoute une imprimante partagée voit une demande d'identifiants administrateur, ou l'installation échoue.

## Diagnostic

Depuis les correctifs « PrintNightmare » (2021), Windows exige par défaut des droits administrateur pour installer un pilote d'imprimante via Point and Print (`RestrictDriverInstallationToAdministrators = 1`).

## Résolution

À privilégier (sécurisé) :
1. **Déployer les imprimantes par GPO** (Préférences > Paramètres du Panneau de configuration > Imprimantes) ou via Intune : l'installation se fait dans le contexte système.
2. **Préinstaller les pilotes** sur les postes (image de base, package logiciel).
3. Utiliser des pilotes **Type 4 / universels** et la GPO **Package Point and Print – Serveurs approuvés** listant uniquement vos serveurs d'impression.

À éviter : remettre `RestrictDriverInstallationToAdministrators` à `0`. Cela rouvre la vulnérabilité ; si c'est indispensable temporairement, le documenter et limiter aux serveurs approuvés.

## Vérification

L'utilisateur standard obtient l'imprimante sans demande d'identifiants.

## Escalader si

Imprimante nécessitant un pilote ancien de type 3 non signé : demander un pilote récent au constructeur.
