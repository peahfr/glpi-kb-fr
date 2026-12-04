---
id: ADS-027
titre: "Bureau à distance : « L'identité de l'ordinateur distant ne peut pas être vérifiée »"
categorie: "Windows Server et Active Directory > Bureau à distance"
niveau: N2
faq: false
mots_cles: [RDP, certificat, identité ordinateur distant, avertissement certificat, Remote Desktop Authentication, PKI]
systemes: [Windows Server, Windows 11, AD CS]
references: ["https://learn.microsoft.com/troubleshoot/windows-server/remote/remote-desktop-listener-certificate-configurations"]
maj: 2026-12
---

## Symptômes

À chaque connexion RDP, un avertissement indique que le certificat n'est pas approuvé ou que le nom ne correspond pas ; les utilisateurs prennent l'habitude de cliquer sur « Oui ».

## Diagnostic

Par défaut, chaque serveur utilise un **certificat auto-signé** que les postes ne connaissent pas. L'avertissement apparaît aussi quand on se connecte par **adresse IP** ou par un alias qui ne figure pas dans le certificat.

## Résolution

1. Avec une PKI interne (AD CS) : créer un modèle de certificat d'authentification serveur (par exemple dérivé de *Ordinateur*, usage « Authentification du serveur » ou « Authentification Bureau à distance »), autoriser l'inscription automatique des serveurs.
2. GPO *Composants Windows › Services Bureau à distance › Hôte de la session Bureau à distance › Sécurité* : « Modèle de certificat d'authentification du serveur » = nom du modèle.
3. Se connecter avec le **nom complet** du serveur.
4. Farm RDS : certificats configurés dans les propriétés du déploiement (Passerelle, Broker, Web Access).

## Vérification

La connexion RDP s'ouvre sans avertissement ; le cadenas de la barre de connexion indique un certificat approuvé.

## Escalader si

Pas de PKI interne : envisager sa mise en place (utile aussi pour LDAPS, Wi-Fi 802.1X, sites internes).
