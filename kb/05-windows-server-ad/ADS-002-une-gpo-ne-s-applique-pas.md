---
id: ADS-002
titre: "Une GPO ne s'applique pas"
categorie: "Windows Server et Active Directory > Stratégies de groupe"
niveau: N2
faq: false
mots_cles: [GPO, stratégie de groupe, gpresult, gpupdate, filtrage de sécurité, WMI, bouclage, rsop]
systemes: [Windows Server 2016+, Windows 10/11]
references: ["gpresult /h rapport.html", "Get-GPResultantSetOfPolicy"]
maj: 2026-12
---

## Symptômes

Un paramètre attendu (lecteur, imprimante, fond d'écran, restriction) n'est pas appliqué sur un poste ou pour un utilisateur.

## Diagnostic

1. Sur le poste : `gpupdate /force` puis `gpresult /h C:\temp\rapport.html` (en admin pour la partie ordinateur). Chercher la GPO dans *Objets refusés* et la raison (« Filtrage de sécurité », « WMI », « Vide »).
2. Vérifier la position de l'objet : la GPO est-elle liée à l'OU qui contient l'**utilisateur** (paramètres utilisateur) ou l'**ordinateur** (paramètres ordinateur) ?
3. Journal : Observateur d'événements > Applications et services > Microsoft > Windows > **GroupPolicy** > Operational.

## Causes probables

- Paramètres utilisateur dans une GPO liée à une OU d'ordinateurs (sans mode de **bouclage**).
- Filtrage de sécurité retiré pour « Utilisateurs authentifiés » sans donner le droit **Lecture** aux ordinateurs (requis depuis MS16-072).
- Filtre WMI faux, GPO désactivée, héritage bloqué, ordre de liaison.
- SYSVOL non répliqué (ADS-012).

## Résolution

1. Corriger la liaison ou activer le bouclage (Configuration ordinateur > Modèles d'administration > Système > Stratégie de groupe > *Mode de traitement par bouclage*).
2. Filtrage : garder « Utilisateurs authentifiés » en **Lecture** dans l'onglet **Délégation**, et appliquer le filtrage via un groupe.
3. Vérifier la cohérence SYSVOL : console GPMC > domaine > onglet **État** (détecte les DC désynchronisés).

## Vérification

La GPO apparaît dans *Objets de stratégie de groupe appliqués* du rapport gpresult et le paramètre est effectif.

## Escalader si

Des GPO s'appliquent différemment selon le DC d'authentification : problème de réplication (ADS-001, ADS-012).
