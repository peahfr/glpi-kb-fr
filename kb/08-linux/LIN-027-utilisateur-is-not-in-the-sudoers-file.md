---
id: LIN-027
titre: "« utilisateur is not in the sudoers file »"
categorie: "Linux > Droits et utilisateurs"
niveau: N2
faq: false
mots_cles: [sudo, sudoers, visudo, not in the sudoers file, groupe sudo, groupe wheel, droits admin]
systemes: [Debian, Ubuntu, RHEL]
references: ["man sudoers", "man visudo"]
maj: 2026-12
---

## Symptômes

`jdupont is not in the sudoers file. This incident will be reported.`

## Diagnostic

```bash
id jdupont                       # membre de sudo (Debian/Ubuntu) ou wheel (RHEL) ?
sudo -l -U jdupont               # droits sudo effectifs (en root)
```

## Résolution

1. Si l'utilisateur doit être administrateur complet (validé) :

```bash
usermod -aG sudo jdupont         # Debian/Ubuntu
usermod -aG wheel jdupont        # RHEL et dérivés
```

   L'utilisateur doit se reconnecter pour que le groupe soit pris en compte.
2. Pour des droits limités (moindre privilège), créer un fichier dédié **avec visudo** (qui vérifie la syntaxe et évite de bloquer sudo) :

```bash
visudo -f /etc/sudoers.d/equipe-web
# %equipe-web ALL=(root) /usr/bin/systemctl restart nginx, /usr/bin/systemctl reload nginx
```

3. Sudo cassé par une erreur de syntaxe et plus de root : `pkexec visudo` si polkit est disponible, sinon procédure LIN-022.

## Vérification

`sudo -l` en tant que l'utilisateur affiche les droits attendus.

## Escalader si

Demande de droits root complets sans justification : validation du responsable de l'infrastructure.
