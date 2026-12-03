---
id: AZ-006
titre: "Réinitialiser le mot de passe ou la clé SSH d'une VM Azure"
categorie: "Microsoft Azure > Machines virtuelles"
niveau: N2
faq: false
mots_cles: [réinitialiser mot de passe VM Azure, reset SSH, VMAccess, az vm user update, Réinitialiser le mot de passe, accès perdu]
systemes: [Azure Virtual Machines (Windows, Linux)]
references: ["az vm user update", "Portail > VM > Aide > Réinitialiser le mot de passe"]
maj: 2026-12
---

## Symptômes

Plus aucun identifiant valide pour se connecter à une VM Azure (mot de passe administrateur oublié, clé SSH perdue).

## Diagnostic

La VM doit être en cours d'exécution avec l'**agent invité Azure** fonctionnel (VM > Propriétés : *État de l'agent : Prêt*).

## Résolution

**Portail** : VM > **Aide** > **Réinitialiser le mot de passe** : choisir *Réinitialiser le mot de passe*, *Réinitialiser la configuration SSH uniquement* ou *Réinitialiser la clé publique SSH*.

**Azure CLI** :

```bash
# Linux : nouvelle clé SSH pour un utilisateur (créé s'il n'existe pas)
az vm user update -g rg-app -n vm-web01 -u adminops --ssh-key-value "$(cat ~/.ssh/id_ed25519.pub)"
# Windows : nouveau mot de passe
az vm user update -g rg-app -n vm-ad01 -u adminlocal -p '<MotDePasseRobuste>'
# Linux : remettre la configuration sshd par défaut si elle est cassée
az vm user reset-ssh -g rg-app -n vm-web01
```

Agent indisponible : console série (si un compte local avec mot de passe existe), ou `az vm repair` pour monter le disque sur une VM de réparation et corriger hors ligne.

Ensuite : enregistrer les identifiants dans le coffre, et privilégier la connexion avec **Microsoft Entra ID** (extension de connexion AAD) pour éviter les comptes locaux partagés.

## Vérification

Connexion réussie avec les nouveaux identifiants.

## Escalader si

Contrôleur de domaine dans Azure : ne pas utiliser cette méthode sur les comptes du domaine ; procédure AD dédiée.
