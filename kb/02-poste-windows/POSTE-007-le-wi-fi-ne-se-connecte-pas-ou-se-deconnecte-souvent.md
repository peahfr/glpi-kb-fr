---
id: POSTE-007
titre: "Le Wi-Fi ne se connecte pas ou se déconnecte souvent"
categorie: "Poste de travail Windows > Réseau"
niveau: N1
faq: false
mots_cles: [Wi-Fi, wifi déconnecté, "Impossible de se connecter à ce réseau", oublier le réseau, pilote wifi, netsh wlan]
systemes: [Windows 10/11]
references: ["netsh wlan show wlanreport"]
maj: 2026-12
---

## Symptômes

« Impossible de se connecter à ce réseau », connexion Wi-Fi qui tombe régulièrement, ou réseau d'entreprise absent de la liste.

## Diagnostic

1. Problème partout ou à un endroit précis (salle de réunion, étage) ? Un seul utilisateur ou plusieurs ?
2. Le mode avion est-il désactivé ? Le bouton Wi-Fi physique (certains portables) est-il activé ?
3. Générer un rapport : `netsh wlan show wlanreport` (fichier HTML dans `C:\ProgramData\Microsoft\Windows\WlanReport`) qui montre les déconnexions et leurs raisons.
4. Mot de passe récemment changé ? Le Wi-Fi d'entreprise (802.1X) peut utiliser les identifiants du compte.

## Causes probables

- Profil Wi-Fi enregistré avec d'anciens paramètres ou un ancien mot de passe.
- Pilote Wi-Fi obsolète, gestion d'alimentation qui coupe la carte.
- Zone mal couverte ou borne saturée.

## Résolution

1. **Oublier** le réseau puis s'y reconnecter :

```cmd
netsh wlan show profiles
netsh wlan delete profile name="NomDuReseau"
```

2. Gestionnaire de périphériques > carte Wi-Fi > **Gestion de l'alimentation** > décocher « Autoriser l'ordinateur à éteindre ce périphérique ».
3. Mettre à jour le pilote Wi-Fi (site du constructeur du PC).
4. Pour le Wi-Fi d'entreprise : vérifier que le compte n'est pas verrouillé (UTIL-001).

## Vérification

Connexion stable pendant une journée ; le rapport WLAN ne montre plus de déconnexions répétées.

## Escalader si

Plusieurs utilisateurs touchés dans la même zone, ou refus d'authentification 802.1X : escalader en N2 réseau (NET-011, NET-012).
