---
id: UTIL-009
titre: "Lecteur réseau absent ou marqué d'une croix rouge"
categorie: "Comptes et accès > Partages et droits"
niveau: N1
faq: false
mots_cles: [lecteur réseau, croix rouge, net use, lecteur mappé, "Impossible de rétablir la connexion", déconnecté]
systemes: [Windows 10/11]
references: ["net use /?", "gpresult /r"]
maj: 2026-12
---

## Symptômes

Le lecteur (ex. `S:`) n'apparaît plus dans l'Explorateur, ou il apparaît avec une croix rouge et le message « Impossible de rétablir toutes les connexions réseau ».

## Diagnostic

1. Le poste est-il sur le réseau de l'entreprise ou connecté au VPN ? Sans cela, les lecteurs restent déconnectés.
2. Tester l'accès direct : `Win + R` > `\\serveur\partage`.
3. Lister les connexions : `net use`.
4. Si les lecteurs sont distribués par GPO : `gpresult /r` (rubrique *Objets de stratégie de groupe appliqués*).

## Causes probables

- Session ouverte avant que le Wi-Fi ou le VPN soit connecté (le script de connexion s'exécute trop tôt).
- Mot de passe changé récemment : le lecteur utilise d'anciens identifiants.
- Serveur indisponible ou renommé.

## Résolution

1. Si le VPN vient d'être connecté : double-cliquer sur le lecteur, souvent suffisant pour le reconnecter.
2. Reconnecter proprement :

```cmd
net use S: /delete
net use S: \\serveur\partage /persistent:yes
```

3. Si la GPO de mappage existe : `gpupdate /force` puis fermer/rouvrir la session.
4. Supprimer les anciens identifiants dans le Gestionnaire d'identification (`cmdkey /list`).

## Vérification

Le lecteur s'ouvre et affiche son contenu ; il est présent après un redémarrage.

## Escalader si

Le chemin `\\serveur\partage` est inaccessible pour plusieurs utilisateurs : incident serveur ou réseau, escalader en N2.
