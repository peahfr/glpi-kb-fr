---
id: LIN-013
titre: "SSH : « WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED! »"
categorie: "Linux > SSH"
niveau: N2
faq: false
mots_cles: [Host key verification failed, REMOTE HOST IDENTIFICATION HAS CHANGED, known_hosts, empreinte, ssh-keygen -R, man-in-the-middle]
systemes: [OpenSSH]
references: ["man ssh-keygen", "ssh-keyscan"]
maj: 2026-12
---

## Symptômes

```
@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@@
@    WARNING: REMOTE HOST IDENTIFICATION HAS CHANGED!     @
...
Host key verification failed.
```

## Diagnostic

La clé d'hôte du serveur ne correspond plus à celle enregistrée dans `~/.ssh/known_hosts`. **Ne pas supprimer l'entrée par réflexe** : vérifier d'abord pourquoi.

Raisons légitimes : serveur réinstallé, VM recréée avec la même IP, adresse IP réattribuée à une autre machine, clés régénérées.

Raison dangereuse : interception (attaque de l'homme du milieu).

## Résolution

1. Confirmer le changement : réinstallation récente ? Comparer l'empreinte annoncée avec celle du serveur, obtenue par un canal sûr (console de l'hyperviseur) :

```bash
ssh-keygen -lf /etc/ssh/ssh_host_ed25519_key.pub     # sur le serveur, via la console
```

2. Si c'est légitime, supprimer l'ancienne entrée côté client :

```bash
ssh-keygen -R serveur.entreprise.local
ssh-keygen -R 10.0.0.25
```

3. Se reconnecter et accepter la nouvelle empreinte après l'avoir vérifiée.
4. Pour les parcs importants : publier les empreintes (enregistrements DNS SSHFP) ou utiliser des certificats d'hôte SSH.

## Vérification

La connexion s'établit sans avertissement.

## Escalader si

Aucune raison légitime n'explique le changement : traiter comme un incident de sécurité réseau (SEC-012).
