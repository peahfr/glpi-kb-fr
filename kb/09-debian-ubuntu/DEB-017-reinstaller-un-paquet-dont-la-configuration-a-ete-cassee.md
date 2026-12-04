---
id: DEB-017
titre: "Réinstaller un paquet dont la configuration a été cassée"
categorie: "Debian et Ubuntu > Paquets"
niveau: N2
faq: false
mots_cles: [dpkg-reconfigure, réinstaller paquet, apt purge, fichier de configuration supprimé, conffiles, force-confmiss]
systemes: [Debian, Ubuntu]
references: ["https://manpages.debian.org/dpkg"]
maj: 2026-12
---

## Symptômes

Un fichier de configuration d'un paquet a été supprimé ou abîmé, et `apt install --reinstall` ne le recrée pas.

## Diagnostic

- `apt install --reinstall` ne remplace pas les fichiers de configuration (*conffiles*) supprimés volontairement : dpkg considère que c'est le choix de l'administrateur.
- Retrouver le paquet propriétaire d'un fichier : `dpkg -S /etc/nginx/nginx.conf`.

## Résolution

1. Reposer les questions de configuration du paquet : `dpkg-reconfigure tzdata` (ou le paquet concerné).
2. Recréer les fichiers de configuration manquants :

```bash
apt install --reinstall -o Dpkg::Options::="--force-confmiss" nginx-common
```

3. Revenir à la configuration d'origine (perte des personnalisations) : sauvegarder `/etc/<paquet>`, puis `apt purge <paquet>` et `apt install <paquet>`.
4. Comparer avec la version d'origine du paquet : `apt download <paquet>` puis `dpkg-deb -x` dans un dossier temporaire.

## Vérification

Le fichier est revenu et le service redémarre (`systemctl restart`).

## Escalader si

Plusieurs fichiers système modifiés sans trace : vérifier l'intégrité avec `debsums -c` et se poser la question d'une compromission (SEC-012).
