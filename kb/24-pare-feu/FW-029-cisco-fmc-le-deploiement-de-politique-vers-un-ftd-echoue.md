---
id: FW-029
titre: "Cisco FMC : le déploiement de politique vers un FTD échoue"
categorie: "Pare-feu > Cisco ASA et FTD"
niveau: N3
faq: false
mots_cles: [Cisco FMC, FTD, déploiement, deployment failed, transcript, politique]
systemes: [Cisco Secure Firewall Management Center 7.x, FTD]
references: ["https://www.cisco.com"]
maj: 2026-12
---

## Symptômes

Le déploiement des modifications depuis FMC se termine en échec ou reste bloqué en cours.

## Diagnostic

1. *Deploy › Deployment History* : ouvrir le déploiement en échec et télécharger le **transcript**, qui contient la commande refusée par le FTD.
2. Vérifier l'état de communication FMC ↔ FTD (FW-030).
3. Espace disque et santé des deux équipements (*System › Health › Monitor*).

## Causes probables

- Objet ou configuration refusé par le FTD (conflit NAT, interface supprimée, objet vide).
- Communication interrompue pendant le déploiement.
- Disque plein sur le FTD.
- Version de FTD non compatible avec une fonction configurée dans FMC.

## Résolution

1. Corriger l'élément cité dans le transcript, puis redéployer.
2. Libérer de l'espace disque selon la procédure Cisco (ne jamais supprimer de fichiers système à la main).
3. Vérifier la matrice de compatibilité FMC/FTD.

## Vérification

Le déploiement passe en *Completed* et la politique affichée sur le FTD correspond à FMC.

## Escalader si

Échecs répétés sans message exploitable : ouvrir un ticket TAC avec le transcript et un *troubleshoot file* généré depuis FMC.
