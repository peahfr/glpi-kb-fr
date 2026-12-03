---
id: SEC-010
titre: "Préserver les preuves avant de remédier un incident"
categorie: "Sécurité et réponse à incident > Réponse à incident"
niveau: N3
faq: false
mots_cles: [forensique, préservation des preuves, chronologie, capture mémoire, image disque, journaux, chaîne de custody, DFIR]
systemes: [Windows, Linux, cloud]
references: ["Guides ANSSI sur la réponse aux incidents"]
maj: 2026-12
---

## Symptômes

Incident de sécurité avéré ou fortement suspecté (compromission de serveur, rançongiciel, accès non autorisé) : la tentation est de tout réinstaller tout de suite, ce qui efface les traces nécessaires pour comprendre l'attaque.

## Diagnostic

Objectif : comprendre **comment** l'attaquant est entré, **ce qu'il a fait** et **ce qu'il a pu emporter**, pour éviter qu'il revienne et pour satisfaire les obligations légales/assurance.

## Résolution

1. **Isoler sans éteindre** : couper le réseau (EDR, pare-feu, port de commutateur) mais laisser la machine allumée.
2. Ouvrir une **chronologie** dès le début (heure de chaque action, qui l'a faite) dans le ticket.
3. Collecter, dans l'ordre de volatilité :
   - mémoire vive (outil validé de capture mémoire, ou instantané de VM **avec mémoire**) ;
   - connexions et processus en cours (`netstat`/`ss`, liste des processus) ;
   - journaux (Windows : Sécurité, Système, PowerShell, Sysmon ; Linux : `/var/log`, journal, historique des shells ; pare-feu, proxy, VPN, Entra/cloud) ;
   - image ou instantané du disque.
4. Copier les journaux centralisés avant leur rotation (prolonger la rétention).
5. Calculer les empreintes (`sha256sum`) des éléments collectés et les stocker hors de l'environnement compromis.
6. Ne pas utiliser de compte possiblement compromis pour l'investigation.
7. Faire appel à un prestataire qualifié (PRIS) si l'incident dépasse les compétences internes.

## Vérification

Les éléments collectés sont horodatés, intègres (empreintes) et stockés de façon sûre ; la chronologie permet de reconstituer l'incident.

## Escalader si

Toujours informer la direction et, selon le cas, l'assureur, les autorités et la CNIL.
