---
id: DEB-010
titre: "Savoir si un redémarrage est nécessaire après des mises à jour"
categorie: "Debian et Ubuntu > Maintenance"
niveau: N2
faq: false
mots_cles: [reboot-required, needrestart, redémarrage nécessaire, services à redémarrer, mise à jour noyau, livepatch]
systemes: [Debian, Ubuntu]
references: ["man needrestart", "/var/run/reboot-required"]
maj: 2026-12
---

## Symptômes

Après une mise à jour, faut-il redémarrer le serveur, ou seulement certains services ?

## Diagnostic

```bash
cat /var/run/reboot-required 2>/dev/null           # présent = redémarrage conseillé (Ubuntu, et Debian avec unattended-upgrades)
cat /var/run/reboot-required.pkgs 2>/dev/null      # paquets responsables
needrestart -b                                     # état noyau + services utilisant d'anciennes bibliothèques
```

Comparer le noyau en cours (`uname -r`) au plus récent installé (`ls /boot/vmlinuz-*`).

## Résolution

1. **Services seulement** (bibliothèque comme OpenSSL ou glibc mise à jour) : `needrestart -r a` redémarre automatiquement les services concernés, ou `-r i` en interactif.
2. **Noyau mis à jour** : un redémarrage est nécessaire pour appliquer le correctif ; le planifier dans la fenêtre de maintenance.
3. Ubuntu Pro : **Livepatch** applique certains correctifs critiques du noyau sans redémarrage (`pro enable livepatch`).
4. Superviser l'indicateur `reboot-required` pour ne pas laisser des serveurs vulnérables des mois (SUP).

## Vérification

`needrestart -b` indique `NEEDRESTART-KSTA: 1` (noyau à jour) et aucun service en attente.

## Escalader si

Serveur en cluster : redémarrer les nœuds un par un en vérifiant le retour du service.
