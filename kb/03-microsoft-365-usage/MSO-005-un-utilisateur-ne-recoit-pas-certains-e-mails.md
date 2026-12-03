---
id: MSO-005
titre: "Un utilisateur ne reçoit pas certains e-mails"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [mail non reçu, courrier indésirable, quarantaine, règle de boîte, Focused Inbox, Autres, suivi des messages]
systemes: [Exchange Online, Outlook]
references: ["Centre d'administration Exchange > Suivi des messages"]
maj: 2026-12
---

## Symptômes

« Je n'ai pas reçu le mail de mon client » alors que l'expéditeur affirme l'avoir envoyé.

## Diagnostic

1. Obtenir : adresse exacte de l'expéditeur, date et heure approximatives, objet.
2. Chez l'utilisateur, vérifier dans l'ordre :
   - l'onglet **Autres** (Boîte de réception Prioritaire) ;
   - **Courrier indésirable** ;
   - les **règles** (Fichier > Gérer les règles et alertes) qui déplacent ou suppriment ;
   - la liste des **expéditeurs bloqués** ;
   - la recherche dans **tous les dossiers**.
3. Vérifier la **quarantaine** : l'utilisateur peut consulter https://security.microsoft.com/quarantine si la stratégie le permet.

## Résolution

1. Message dans Courrier indésirable : clic droit > **Courrier indésirable** > **Jamais bloquer l'expéditeur**.
2. Règle fautive : la désactiver ou la corriger.
3. Message en quarantaine : le libérer (ou demander au N2 si l'utilisateur n'a pas le droit).
4. Rien trouvé : faire un **suivi des messages** côté admin (ENTRA-006) pour savoir si le message est arrivé chez Microsoft.

## Vérification

Le message est retrouvé ou un nouvel envoi test de l'expéditeur arrive en boîte de réception.

## Escalader si

Le suivi des messages ne montre aucune trace : le problème est côté expéditeur (demander le message de non-remise reçu). Messages légitimes systématiquement en indésirable : vérifier SPF/DKIM/DMARC (ENTRA-008).
