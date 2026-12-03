---
id: GLPI-005
titre: "GLPI n'envoie plus les notifications e-mail"
categorie: "GLPI > Messagerie"
niveau: N2
faq: false
mots_cles: [notifications GLPI, SMTP, file d'attente des notifications, queuednotification, e-mail de test, Microsoft 365 SMTP]
systemes: [GLPI 10/11/12]
references: ["Configuration > Notifications > Configuration des suivis par courriels"]
maj: 2026-12
---

## Symptômes

Demandeurs et techniciens ne reçoivent plus de mails (création de ticket, suivi, solution).

## Diagnostic

1. *Configuration > Notifications* : notifications activées globalement et par courriel ?
2. *Configuration des suivis par courriels* : **Envoyer un courriel de test** — lire l'erreur SMTP.
3. *Administration > File d'attente des notifications* (ou équivalent selon la version) : messages en attente avec un nombre d'essais élevé ?
4. Action automatique **queuednotification** exécutée (GLPI-003) ?

## Résolution

1. Paramètres SMTP corrects : serveur, port (587 STARTTLS / 465 SSL), authentification, adresse d'expédition autorisée.
2. Microsoft 365 : mêmes contraintes que pour un copieur (IMP-006) — SMTP AUTH autorisé pour la boîte, ou relais via connecteur/relais interne, ou envoi OAuth selon les capacités de votre version.
3. Relancer les envois en attente après correction (ils sont renvoyés par l'action automatique).
4. Vérifier SPF/DKIM du domaine expéditeur pour éviter que les notifications partent en spam (ENTRA-008).

## Vérification

Le courriel de test arrive et la file d'attente se vide.

## Escalader si

Mails reçus en indésirables chez les destinataires : configuration DNS du domaine d'envoi.
