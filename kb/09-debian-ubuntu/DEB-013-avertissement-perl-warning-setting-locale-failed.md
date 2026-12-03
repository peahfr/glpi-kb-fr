---
id: DEB-013
titre: "Avertissement « perl: warning: Setting locale failed »"
categorie: "Debian et Ubuntu > Système"
niveau: N2
faq: false
mots_cles: [locale, Setting locale failed, LC_ALL, locale-gen, dpkg-reconfigure locales, fr_FR.UTF-8]
systemes: [Debian, Ubuntu]
references: ["man locale-gen", "man locale"]
maj: 2026-12
---

## Symptômes

```
perl: warning: Setting locale failed.
perl: warning: Please check that your locale settings: LANGUAGE = (unset), LC_ALL = (unset), LANG = "fr_FR.UTF-8"
```

Affiché à chaque commande apt, ou caractères accentués mal affichés.

## Diagnostic

```bash
locale
locale -a           # locales réellement générées sur le serveur
```

Cause habituelle : le client SSH transmet sa locale (`SendEnv LANG LC_*`) que le serveur n'a pas générée.

## Résolution

1. Générer la locale :

```bash
dpkg-reconfigure locales          # cocher fr_FR.UTF-8 (et en_US.UTF-8), choisir la locale par défaut
# ou non interactif :
sed -i 's/^# *fr_FR.UTF-8/fr_FR.UTF-8/' /etc/locale.gen && locale-gen
update-locale LANG=fr_FR.UTF-8
```

2. Alternative : ne pas transmettre la locale du poste (retirer `SendEnv LANG LC_*` dans `/etc/ssh/ssh_config` côté client).
3. Se reconnecter.

## Vérification

`locale` n'affiche plus d'erreur et apt ne produit plus l'avertissement.

## Escalader si

Problème d'encodage dans une application (base de données, fichiers) : vérifier son propre paramétrage d'encodage.
