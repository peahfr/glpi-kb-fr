---
id: VIRT-008
titre: "Tester régulièrement la restauration des sauvegardes"
categorie: "Virtualisation et sauvegarde > Stratégie de sauvegarde"
niveau: N2
faq: false
mots_cles: [test de restauration, SureBackup, restauration instantanée, PRA, RTO, RPO, sauvegarde vérifiée]
systemes: [Veeam, Proxmox Backup Server, toutes solutions]
references: ["Veeam SureBackup", "proxmox-backup-client"]
maj: 2026-12
---

## Symptômes

Les sauvegardes sont « vertes » mais personne n'a vérifié récemment qu'une restauration fonctionne réellement.

## Diagnostic

Questions à se poser : quand a eu lieu le dernier test de restauration complète ? Combien de temps a-t-elle pris (RTO réel) ? Les données étaient-elles cohérentes (base qui démarre, application utilisable) ?

## Résolution

1. **Planifier des tests** (ex. mensuels) et les tracer dans GLPI : un serveur critique différent chaque mois.
2. Types de tests :
   - restauration de fichiers isolés (rapide, hebdomadaire) ;
   - restauration complète d'une VM dans un réseau isolé (sans conflit d'IP/nom avec la production) ;
   - test applicatif : la base de données démarre, l'application répond.
3. Automatiser quand c'est possible : **SureBackup** (Veeam) démarre les VM depuis la sauvegarde dans un laboratoire virtuel et lance des tests (ping, ports, scripts) ; Proxmox Backup Server propose la **vérification** des sauvegardes.
4. Mesurer et documenter le **RTO** obtenu et le comparer à l'engagement.
5. Tester aussi la restauration depuis la **copie hors site / immuable** (VIRT-010).

## Vérification

Un compte rendu de test récent existe pour chaque système critique.

## Escalader si

Un test échoue : traiter comme un incident majeur (la sauvegarde n'est pas exploitable).
