---
id: VIRT-020
titre: "Veeam : redémarrer une VM en urgence depuis la sauvegarde (Instant Recovery)"
categorie: "Virtualisation et sauvegarde > Veeam"
niveau: N3
faq: false
mots_cles: [Veeam, Instant Recovery, restauration instantanée, vPower NFS, migration vers la production, PRA]
systemes: [Veeam Backup & Replication 12 / 13, VMware vSphere, Hyper-V]
references: ["https://helpcenter.veeam.com"]
maj: 2026-12
---

## Symptômes

Un serveur critique est perdu (corruption, rançongiciel, suppression) et doit redémarrer le plus vite possible, avant une restauration complète.

## Diagnostic

1. Identifier le **point de restauration sain** (antérieur à l'incident ; en cas de rançongiciel, vérifier qu'il n'est pas déjà chiffré, et privilégier une restauration dans un réseau isolé).
2. Vérifier la capacité de l'hyperviseur cible (CPU, mémoire) et du référentiel de sauvegarde (les disques sont lus directement depuis la sauvegarde).

## Résolution

1. Console Veeam › *Home* › *Backups* › VM › **Instant Recovery** › vers l'hyperviseur, l'hôte et le réseau voulus. Pour les VM VMware, Veeam présente la sauvegarde comme un datastore temporaire.
2. Démarrer la VM, la connecter d'abord à un réseau isolé si un doute subsiste sur sa propreté.
3. Valider le fonctionnement avec le métier.
4. **Finaliser** rapidement : *Migrate to production* (déplacement à chaud vers le stockage de production), car les performances depuis le référentiel sont limitées et la VM dépend de la sauvegarde tant qu'elle n'est pas migrée.

## Vérification

La VM tourne depuis le stockage de production, la session Instant Recovery est terminée, et la sauvegarde suivante s'exécute.

## Escalader si

Incident de sécurité : coordonner avec la réponse à incident (SEC-003, SEC-010) avant toute remise en production.
