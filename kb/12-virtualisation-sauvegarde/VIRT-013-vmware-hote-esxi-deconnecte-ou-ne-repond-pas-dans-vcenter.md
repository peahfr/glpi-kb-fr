---
id: VIRT-013
titre: "VMware : hôte ESXi déconnecté ou « ne répond pas » dans vCenter"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N2
faq: false
mots_cles: [ESXi, vCenter, not responding, déconnecté, hostd, vpxa, agents de gestion, port 902]
systemes: [VMware vSphere 7 / 8, ESXi]
references: ["https://knowledge.broadcom.com"]
maj: 2026-12
---

## Symptômes

Un hôte apparaît « Déconnecté » ou « Ne répond pas » dans vCenter ; ses VM sont grisées mais continuent souvent de fonctionner.

## Diagnostic

1. Les VM de l'hôte répondent-elles ? (si oui, seule la gestion est touchée)
2. Ping et accès à l'interface web de l'hôte (`https://<esxi>/ui`) depuis vCenter.
3. Flux entre vCenter et l'hôte : TCP 443, et TCP/UDP 902 (battement de cœur).
4. Journaux de l'hôte : `/var/log/hostd.log`, `/var/log/vpxa.log`.

## Causes probables

- Agents de gestion (`hostd`, `vpxa`) figés.
- Problème réseau sur le réseau de gestion (VLAN, pare-feu).
- Datastore inaccessible (APD/PDL) qui bloque `hostd`.
- Certificat de l'hôte expiré ou régénéré.

## Résolution

1. Redémarrer les agents de gestion (sans impact sur les VM en cours) : console DCUI › *Troubleshooting Options* › *Restart Management Agents*, ou en SSH :

```text
/etc/init.d/hostd restart
/etc/init.d/vpxa restart
```

2. Dans vCenter : clic droit sur l'hôte › *Connexion* › *Connecter*.
3. Vérifier le stockage (chemins morts, LUN retirée).
4. Si nécessaire, retirer puis rajouter l'hôte dans vCenter (en dernier recours, les VM restent sur l'hôte).

## Vérification

L'hôte est « Connecté », ses VM sont gérables et les alarmes disparaissent.

## Escalader si

L'hôte ne répond plus du tout (y compris les VM) : vérifier la HA du cluster et l'état matériel via la console de gestion (iDRAC, iLO).
