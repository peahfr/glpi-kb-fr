---
id: SEC-011
titre: "Clé d'accès cloud ou secret exposé publiquement"
categorie: "Sécurité et réponse à incident > Cloud"
niveau: N3
faq: false
mots_cles: [clé AWS exposée, secret Azure exposé, access key leak, GitHub public, AWSCompromisedKeyQuarantine, rotation, minage de cryptomonnaie]
systemes: [AWS, Azure, GitHub, GitLab]
references: ["AWS CloudTrail", "Journaux d'activité Azure"]
maj: 2026-12
---

## Symptômes

Alerte du fournisseur (AWS envoie une notification et applique une politique de quarantaine sur les clés détectées publiquement ; GitHub *secret scanning*), facture cloud qui explose (instances GPU lancées pour du minage), ressources inconnues créées.

## Diagnostic

1. Identifier la clé (utilisateur IAM, principal de service Azure) et ses droits.
2. Activité de la clé depuis la date d'exposition :
   - AWS : **CloudTrail** filtré sur l'`AccessKeyId` (toutes les régions) ;
   - Azure : **journal d'activité** et journaux de connexion des principaux de service.
3. Ressources créées dans **toutes les régions** (les attaquants utilisent des régions inhabituelles).

## Résolution

1. **Désactiver** la clé immédiatement (`aws iam update-access-key --status Inactive …` ; Azure : supprimer le secret/certificat du principal de service), puis la supprimer après remplacement.
2. Révoquer les sessions temporaires déjà obtenues (AWS : politique de refus sur les jetons émis avant une date ; Azure : révocation).
3. Supprimer les ressources créées par l'attaquant, les utilisateurs/clés/rôles qu'il a pu ajouter (persistance).
4. Remplacer le secret dans les applications par une identité sans secret (rôles IAM, identités managées, OIDC : CICD-014).
5. Nettoyer le dépôt (CICD-010) et contacter le support du fournisseur pour la facturation abusive.

## Vérification

Clé désactivée, aucune activité résiduelle, aucune ressource ni identité inconnue dans le compte/abonnement.

## Escalader si

Droits administrateur sur le compte cloud : incident majeur, audit complet de l'environnement.
