---
id: GLPI-004
titre: "Le collecteur de mails ne crée plus de tickets (Microsoft 365 / IMAP)"
categorie: "GLPI > Messagerie"
niveau: N2
faq: false
mots_cles: [collecteur de mails, mailgate, IMAP, OAuth, Microsoft 365, authentification moderne, tickets par mail, refusés]
systemes: [GLPI 10/11/12, Exchange Online, IMAP]
references: ["Configuration > Collecteurs", "Plugin OAuth IMAP"]
maj: 2026-12
---

## Symptômes

Les e-mails envoyés à l'adresse du support ne deviennent plus des tickets ; le test de connexion du collecteur échoue, ou les messages arrivent dans « Courriels refusés ».

## Diagnostic

1. *Configuration > Collecteurs* > le collecteur > **Tester la connexion** et lire l'erreur.
2. L'action automatique **mailgate** s'exécute-t-elle (GLPI-003) ?
3. *Courriels refusés* : raison du refus (expéditeur inconnu, règle d'import, taille).
4. Microsoft 365 : l'authentification de base IMAP n'est plus acceptée ; il faut une authentification **OAuth**.

## Résolution

1. **Microsoft 365** : enregistrer une application dans Entra ID (permission IMAP déléguée ou accès application à la boîte), puis configurer le collecteur via le plugin d'authentification OAuth pour IMAP compatible avec votre version de GLPI ; vérifier que IMAP est activé sur la boîte (`Set-CASMailbox support@entreprise.fr -ImapEnabled $true`).
2. Autres serveurs IMAP : chaîne de connexion correcte (`imap.serveur:993/imap/ssl`), identifiants, certificat.
3. Expéditeurs refusés : règles métier pour les tickets / option d'import des expéditeurs inconnus selon la politique.
4. Messages trop volumineux : ajuster la taille maximale dans le collecteur (WEB-004 si l'envoi web est aussi concerné).

## Vérification

Un e-mail test crée un ticket en moins de quelques minutes.

## Escalader si

Boîte partagée avec beaucoup de volume : envisager un traitement dédié et surveiller la file.
