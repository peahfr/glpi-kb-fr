---
id: MSO-002
titre: "Outlook demande le mot de passe en boucle"
categorie: "Microsoft 365 (utilisateurs) > Outlook"
niveau: N1
faq: false
mots_cles: [Outlook mot de passe en boucle, fenêtre d'identification, gestionnaire d'identification, authentification moderne, déconnecté]
systemes: [Microsoft 365 Apps]
references: ["cmdkey /list", "dsregcmd /status"]
maj: 2026-12
---

## Symptômes

Une fenêtre d'identification réapparaît sans cesse dans Outlook (ou Teams/OneDrive), même avec le bon mot de passe. Outlook affiche « Déconnecté » ou « Mot de passe nécessaire ».

## Diagnostic

1. Le mot de passe a-t-il été changé récemment ? Le compte est-il verrouillé (UTIL-001) ?
2. Se connecter à https://outlook.office.com : si cela échoue aussi, problème de compte ; si cela fonctionne, problème de jetons locaux.
3. Vérifier l'état du poste : `dsregcmd /status` (*AzureAdJoined* / *DomainJoined*, et *AzureAdPrt : YES* attendu sur un poste joint).

## Résolution

1. Dans Outlook : Fichier > **Compte Office** > **Se déconnecter**, fermer toutes les applications Office, rouvrir et se reconnecter.
2. Supprimer les identifiants Office enregistrés : **Gestionnaire d'identification** > **Informations d'identification Windows** > supprimer les entrées `MicrosoftOffice16_Data:…` et celles contenant l'adresse de l'utilisateur.
3. Paramètres > **Comptes** > **Accès professionnel ou scolaire** : si le compte apparaît en erreur, le déconnecter et le reconnecter (uniquement sur un poste non joint à Entra).
4. Redémarrer le poste (rafraîchissement du jeton PRT).

## Vérification

Outlook reste connecté après un redémarrage, sans nouvelle demande.

## Escalader si

`dsregcmd /status` montre un poste qui n'est plus joint ou un PRT absent sur un parc géré : escalader en N2 (ENTRA-004).
