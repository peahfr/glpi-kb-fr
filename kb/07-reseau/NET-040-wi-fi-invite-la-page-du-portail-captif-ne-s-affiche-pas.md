---
id: NET-040
titre: "Wi-Fi invité : la page du portail captif ne s'affiche pas"
categorie: "Réseau > Wi-Fi"
niveau: N1
faq: true
mots_cles: [portail captif, Wi-Fi invité, page de connexion, visiteur, hotspot, connexion Wi-Fi]
systemes: [Windows, macOS, iOS, Android]
references: ["http://neverssl.com"]
maj: 2026-12
---

## Symptômes

Vous êtes connecté au Wi-Fi invité, mais la page de connexion (acceptation des conditions ou saisie d'un code) ne s'ouvre pas et aucun site ne fonctionne.

## Diagnostic

Le portail captif s'affiche quand l'appareil essaie d'ouvrir une page **non sécurisée** (http). Les sites en https ne peuvent pas être redirigés, et un VPN ou un DNS personnalisé empêche la redirection.

## Résolution

1. Ouvrir un navigateur et saisir l'adresse `http://neverssl.com` : la page du portail doit apparaître.
2. Désactiver temporairement le VPN personnel ou d'entreprise, le temps de valider le portail.
3. Désactiver le « DNS sécurisé » personnalisé du navigateur ou de l'appareil si vous l'avez configuré.
4. Oublier le réseau Wi-Fi, puis s'y reconnecter.
5. Sur téléphone, désactiver temporairement les données mobiles pour forcer l'utilisation du Wi-Fi.

## Vérification

Après validation du portail, les sites s'ouvrent normalement.

## Escalader si

La page ne s'affiche toujours pas sur plusieurs appareils : signaler au support informatique (le portail peut être en panne pour tous les invités).
