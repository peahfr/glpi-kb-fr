---
id: FW-034
titre: "Palo Alto : le commit échoue"
categorie: "Pare-feu > Palo Alto Networks"
niveau: N2
faq: false
mots_cles: [Palo Alto, PAN-OS, commit failed, validate, show jobs, Panorama]
systemes: [Palo Alto PAN-OS 10.x / 11.x, Panorama]
references: ["https://docs.paloaltonetworks.com"]
maj: 2026-12
---

## Symptômes

Après des modifications, le commit se termine par « Commit failed » ; ou un *push* depuis Panorama échoue sur un pare-feu.

## Diagnostic

1. Valider sans appliquer : bouton *Validate* (ou `validate full` en CLI) qui liste les erreurs.
2. Détail des tâches : `show jobs all` puis `show jobs id <n>`.
3. Panorama : *Commit › Push Status* par équipement.

## Causes probables

- Objet référencé mais supprimé, ou objet vide.
- Conflit de configuration (adresse IP en double, route invalide, interface sans zone).
- Contenu applicatif (App-ID) trop ancien pour une application utilisée dans une règle.
- Modification concurrente par un autre administrateur (verrou de configuration).

## Résolution

1. Corriger chaque erreur citée par la validation.
2. Mettre à jour le contenu applicatif et des menaces (*Device › Dynamic Updates*).
3. Coordonner avec les autres administrateurs (verrous, *commit* partiel par administrateur).
4. Revenir à une configuration connue si nécessaire : *Device › Setup › Operations › Revert*.

## Vérification

Le commit se termine en *Succeeded* et la configuration en cours correspond à la configuration candidate.

## Escalader si

Échec persistant sans message clair : ouvrir un ticket éditeur avec la sortie `show jobs id`.
