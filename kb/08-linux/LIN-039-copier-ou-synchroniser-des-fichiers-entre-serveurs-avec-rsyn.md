---
id: LIN-039
titre: "Copier ou synchroniser des fichiers entre serveurs avec rsync"
categorie: "Linux > Fichiers"
niveau: N2
faq: false
mots_cles: [rsync, synchronisation, copie, migration, --delete, dry-run, SSH]
systemes: [Linux]
references: ["https://download.samba.org/pub/rsync/rsync.1"]
maj: 2026-12
---

## Symptômes

Il faut migrer des données vers un nouveau serveur, ou maintenir une copie d'un dossier, sans tout recopier à chaque fois.

## Diagnostic

Points d'attention :
- la **barre oblique finale** de la source change le résultat : `src/` copie le **contenu** de src, `src` copie le **dossier** lui-même ;
- `--delete` supprime dans la destination ce qui n'existe plus dans la source : toujours tester d'abord.

## Résolution

1. Simulation :

```bash
rsync -aHAX --info=progress2 --delete --dry-run /srv/data/ svc-sync@srv-new:/srv/data/
```

- `-a` : récursif, conserve droits, dates, liens ; `-H` liens physiques ; `-A` ACL ; `-X` attributs étendus.

2. Exécution réelle : retirer `--dry-run`.
3. Migration : une première copie à chaud, puis une copie finale courte après l'arrêt de l'application (seuls les changements sont transférés).
4. Exclure les fichiers temporaires : `--exclude 'cache/'`.
5. Limiter le débit en journée : `--bwlimit=50M`.

## Vérification

Une seconde exécution en `--dry-run` n'affiche plus de différence, et les droits sont identiques (`ls -l`, `getfacl`).

## Escalader si

rsync n'est pas une sauvegarde (une suppression ou un chiffrement par rançongiciel est répliqué) : utiliser un vrai outil de sauvegarde avec historique.
