---
id: FW-012
titre: "FortiGate : sauvegarder et restaurer la configuration"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, sauvegarde, backup, restore, configuration, chiffrement, FortiManager]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Avant une modification importante, une mise à jour ou un remplacement matériel, il faut une copie fiable de la configuration.

## Diagnostic

- Une sauvegarde **non chiffrée** contient des secrets (mots de passe chiffrés de façon réversible, clés prépartagées) : à stocker comme un secret.
- Une sauvegarde **chiffrée** nécessite son mot de passe pour être restaurée.

## Résolution

1. Interface graphique : menu administrateur (en haut à droite) › *Configuration* › *Backup* › stockage local, avec chiffrement.
2. En CLI vers un serveur :

```text
execute backup config tftp fgt-siege-2026-12-04.conf 10.0.10.5
execute backup config sftp fgt-siege-2026-12-04.conf 10.0.10.5:/backups/ svc-backup <mot de passe>
```

3. Automatiser : FortiManager, ou script planifié qui récupère la configuration par l'API REST et la versionne dans un dépôt privé.
4. Restaurer : *Configuration* › *Restore* (l'équipement redémarre) ou `execute restore config tftp <fichier> <ip>`. Un modèle différent demande d'adapter les noms d'interfaces.

## Vérification

Le fichier s'ouvre (texte en clair ou chiffré selon le choix), contient la ligne `#config-version=` correspondant au modèle et à la version, et la restauration a été testée au moins une fois sur un équipement de test.

## Escalader si

Restauration vers un autre modèle ou une autre version majeure : passer par FortiConverter ou le support.
