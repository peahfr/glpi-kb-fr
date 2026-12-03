---
id: IMP-006
titre: "Le scan vers e-mail échoue (copieur et Microsoft 365)"
categorie: "Impression et périphériques > Numérisation"
niveau: N2
faq: false
mots_cles: [scan to mail, SMTP, smtp.office365.com, 587, SMTP AUTH, relais SMTP, copieur e-mail]
systemes: [Copieurs multifonctions, Exchange Online]
references: ["Set-CASMailbox -SmtpClientAuthenticationDisabled", "Connecteurs Exchange Online"]
maj: 2026-12
---

## Symptômes

« Erreur d'envoi », « Authentification SMTP refusée » ou « Connexion au serveur SMTP impossible » lors d'une numérisation vers e-mail.

## Diagnostic

1. Relever la configuration SMTP du copieur : serveur, port, TLS, compte.
2. Côté Microsoft 365, vérifier si l'**authentification SMTP de base** est autorisée pour la boîte utilisée (elle est désactivée par défaut et Microsoft la retire progressivement).

## Résolution

Trois options, de la plus simple à la plus robuste :

1. **SMTP AUTH (client submission)** : `smtp.office365.com`, port **587**, **STARTTLS**, compte licencié. Autoriser l'authentification SMTP pour cette seule boîte :

```powershell
Set-CASMailbox scan@entreprise.fr -SmtpClientAuthenticationDisabled $false
```

   Vérifier ensuite que la fin annoncée de l'authentification de base pour SMTP AUTH ne vous concerne pas (dates publiées par Microsoft), sinon passer à l'option 3.
2. **Envoi direct** (vers des destinataires internes uniquement) : serveur = enregistrement MX du domaine (`entreprise-fr.mail.protection.outlook.com`), port 25, sans authentification, depuis l'IP publique fixe du site.
3. **Relais via connecteur** : créer un connecteur entrant dans Exchange Online qui autorise l'IP publique fixe du site, ou passer par un relais SMTP interne (Postfix) qui s'authentifie vers Microsoft 365.

## Vérification

Un scan test arrive dans la boîte de l'utilisateur.

## Escalader si

Pas d'IP publique fixe et SMTP AUTH interdit par la politique de sécurité : prévoir un relais SMTP interne ou une solution de numérisation vers le cloud.
