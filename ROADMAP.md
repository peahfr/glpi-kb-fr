# Feuille de route des fiches

Fiches prévues, par domaine. **Chaque ligne peut devenir une contribution** : ouvrez une issue « Nouvelle fiche » en indiquant le titre, ou proposez directement la fiche (voir [CONTRIBUTING.md](CONTRIBUTING.md)).

Légende : `N1` support utilisateurs · `N2` administration système/réseau · `N3` expertise, DevOps, cloud, sécurité.

## Comptes et accès (UTIL)
- [x] N1 — Compte désactivé par erreur : réactivation et vérifications → UTIL-013
- [ ] N1 — Changer son mot de passe depuis un poste Windows (Ctrl+Alt+Suppr)
- [ ] N2 — Utilisateur membre de trop de groupes : jeton Kerberos trop volumineux
- [x] N2 — Comptes d'urgence (break glass) : création et surveillance → SEC-023
- [ ] N2 — Passer aux clés FIDO2 / passkeys pour la MFA
- [ ] N2 — Synchronisation des mots de passe AD → Entra ID en échec

## Poste de travail Windows (POSTE)
- [x] N1 — Le PC ne s'allume plus / reste sur écran noir → POSTE-020
- [x] N1 — Batterie du portable qui se décharge très vite → POSTE-021
- [ ] N1 — Navigateur lent ou envahi de publicités (extensions)
- [x] N1 — Restaurer un fichier supprimé sur le poste (corbeille, historique OneDrive) → POSTE-025
- [ ] N2 — Réinitialiser un poste à distance (Intune Fresh Start / Autopilot Reset)
- [ ] N2 — Windows Update : mise à jour de fonctionnalité bloquée (Windows 11 24H2/25H2)
- [x] N2 — Applications Win32 Intune en échec d'installation (IME logs) → ENTRA-014
- [ ] N2 — Activation Windows en échec (KMS, abonnement)
- [ ] N2 — Démarrage lent : analyser avec l'Observateur d'événements (Diagnostics-Performance)

## Microsoft 365 (MSO)
- [x] N1 — Outlook : la recherche ne trouve plus rien (index) → MSO-019
- [ ] N1 — Teams : réunion dont le son est haché (réseau, VPN)
- [ ] N1 — Teams : notifications absentes
- [x] N1 — Partager un fichier OneDrive avec un externe → MSO-026
- [x] N1 — Récupérer une version précédente d'un fichier Office → MSO-022
- [ ] N1 — Excel : liens vers d'autres classeurs cassés après migration SharePoint

## Impression et périphériques (IMP)
- [x] N1 — Imprimer en sécurisé (badge, code PIN) sur un copieur → IMP-013
- [x] N2 — Universal Print : mise en place et dépannage → IMP-016
- [ ] N2 — Déployer les imprimantes par Intune

## Windows Server et Active Directory (ADS)
- [ ] N2 — Créer une GPO de sécurité de base (mots de passe, verrouillage, audit)
- [x] N2 — DFS Namespaces : un lien ne répond plus → ADS-022
- [x] N2 — Serveur de fichiers : quotas et filtrage (FSRM) → ADS-021
- [x] N2 — IIS : erreur 500.19 / pool d'applications arrêté → WEB-014
- [x] N3 — Migrer les contrôleurs de domaine vers Windows Server 2025 → ADS-020
- [x] N3 — Relever le niveau fonctionnel de la forêt → ADS-020
- [x] N3 — Désactiver NTLMv1 et SMBv1 sans casser la production → ADS-024
- [x] N3 — Modèle de tiering AD et postes d'administration dédiés (PAW) → ADS-025
- [x] N3 — Audit de sécurité AD (PingCastle, Purple Knight) : traiter les résultats → ADS-025

## Microsoft 365, Entra ID, Intune (ENTRA)
- [ ] N2 — Accès conditionnel : modèle de stratégies de base
- [x] N2 — Intune : déployer une application Win32 → ENTRA-014
- [ ] N2 — Intune : profils de configuration en conflit
- [ ] N2 — Exchange Online : règle de transport pour bannière « expéditeur externe »
- [ ] N2 — Teams Phone : un numéro n'est pas attribué / appels sortants impossibles
- [ ] N3 — Migrer de Entra Connect Sync vers Cloud Sync

## Réseau (NET)
- [ ] N2 — Remplacer un commutateur à l'identique (sauvegarde/restauration de configuration)
- [x] N2 — Sauvegarder automatiquement la configuration des équipements (Oxidized, RANCID) → NET-030
- [ ] N2 — QoS : prioriser la voix et la visio
- [x] N3 — VRRP/HSRP : la passerelle virtuelle bascule en boucle → NET-035
- [x] N3 — DHCP snooping et Dynamic ARP Inspection → NET-038
- [ ] N3 — NAC 802.1X filaire (MAB pour imprimantes et téléphones)
- [x] N3 — SD-WAN : un site bascule sur le lien de secours → FW-015
- [x] N3 — FortiGate : SSL-VPN / IPsec dial-up : diagnostic → FW-004, FW-005
- [ ] N3 — IPv6 : préférer ou désactiver proprement

## Linux (LIN)
- [ ] N2 — Créer un service systemd pour une application maison
- [ ] N2 — Analyser un core dump
- [ ] N2 — Rejoindre un domaine Active Directory (realmd, SSSD)
- [ ] N2 — Chiffrement de disque LUKS : déverrouillage réseau (Clevis/Tang)
- [x] N2 — Noyau qui panique au démarrage (revenir au noyau précédent) → LIN-035
- [ ] N2 — Sauvegarde de serveur avec Borg / Restic
- [ ] N3 — Analyser les performances avec perf et eBPF (bcc, bpftrace)

## Debian et Ubuntu (DEB)
- [ ] N2 — Créer un miroir APT local (apt-cacher-ng, aptly)
- [x] N2 — Ubuntu Pro : activer ESM et Livepatch → DEB-016
- [x] N2 — Cloud-init : déboguer la première configuration d'une VM → DEB-018

## Serveurs web et certificats (WEB)
- [x] N2 — nginx : configurer un reverse proxy WebSocket → WEB-011
- [ ] N2 — Activer HTTP/2 et HTTP/3
- [ ] N2 — Certificat wildcard avec challenge DNS-01
- [ ] N2 — En-têtes de sécurité HTTP (CSP, HSTS, X-Frame-Options)
- [ ] N3 — WAF (ModSecurity/Coraza) : gérer les faux positifs

## Bases de données (BDD)
- [x] N2 — MariaDB : réplication primaire/réplica cassée → BDD-017
- [ ] N2 — PostgreSQL : mettre à niveau une version majeure (pg_upgrade)
- [ ] N3 — PostgreSQL : haute disponibilité avec Patroni
- [ ] N3 — Redis Sentinel : bascule qui ne se fait pas
- [x] N3 — SQL Server : base en mode suspect / journal de transactions plein → BDD-013

## Virtualisation et sauvegarde (VIRT)
- [x] N2 — Proxmox Backup Server : vérification et restauration → VIRT-017
- [ ] N2 — Proxmox : migration à chaud qui échoue
- [x] N2 — Migrer des VM VMware vers Proxmox → VIRT-021
- [ ] N2 — Hyper-V : réplication en erreur
- [ ] N3 — Ceph (Proxmox) : HEALTH_WARN / OSD down

## Conteneurs (DOCK)
- [x] N3 — Podman rootless : services systemd (Quadlet) → DOCK-013
- [x] N3 — Scanner les images (Trivy) et corriger les vulnérabilités → DOCK-014
- [ ] N3 — Traefik : certificat non généré / routeur non pris en compte

## Kubernetes (K8S)
- [x] N3 — cert-manager : certificat bloqué en « Issuing » → K8S-026
- [ ] N3 — Velero : sauvegarde et restauration d'un namespace
- [ ] N3 — Kyverno / politiques d'admission : pod refusé
- [x] N3 — Mettre à niveau un cluster kubeadm → K8S-024
- [ ] N3 — Cilium / Calico : diagnostiquer le réseau des pods
- [ ] N3 — Longhorn / stockage distribué : volume dégradé
- [x] N3 — External Secrets Operator : secret non synchronisé → K8S-030

## CI/CD (CICD)
- [ ] N3 — GitLab : registre de conteneurs plein (politique de nettoyage)
- [ ] N3 — Signer les images et générer un SBOM (cosign, syft)
- [x] N3 — Renovate / Dependabot : automatiser les mises à jour de dépendances → CICD-020
- [ ] N3 — Environnements de revue (review apps) éphémères
- [ ] N3 — Tekton / Argo Workflows : pipeline bloqué

## Infrastructure as Code (IAC)
- [ ] N3 — Terraform : structurer les environnements (modules, workspaces, Terragrunt)
- [ ] N3 — Terraform : migrer l'état vers un backend distant
- [ ] N3 — Ansible : tester ses rôles avec Molecule
- [x] N3 — Packer : construire des images de VM standardisées → IAC-015

## Sécurité et réponse à incident (SEC)
- [ ] N2 — Microsoft Defender for Endpoint : intégrer un poste (onboarding)
- [x] N2 — Analyser un fichier suspect sans risque (bac à sable) → SEC-025
- [x] N2 — Wazuh : agent déconnecté / règles de détection → SEC-027
- [ ] N3 — Rechercher une compromission Active Directory (comptes, GPO, DCSync)
- [ ] N3 — Durcissement CIS / ANSSI d'un serveur Linux
- [x] N3 — Gestion des comptes à privilèges (bastion, coffre) → SEC-023, SEC-028
- [ ] N3 — Exercice de crise cyber : préparer un scénario

## Supervision (SUP)
- [ ] N2 — Grafana : créer un tableau de bord d'exploitation utile
- [x] N2 — Uptime Kuma : supervision externe des sites → SUP-011
- [ ] N2 — Envoyer les alertes vers GLPI (création automatique de tickets)
- [ ] N3 — OpenTelemetry : instrumenter une application
- [ ] N3 — Définir des SLO et des budgets d'erreur

## Microsoft Azure (AZ)
- [x] N2 — Azure Arc : intégrer des serveurs sur site → AZ-021
- [ ] N2 — Azure Update Manager : correctifs planifiés des VM
- [x] N2 — Azure Files : montage SMB impossible (port 445 bloqué) → AZ-018
- [ ] N3 — Azure Firewall : flux bloqué, lecture des journaux
- [ ] N3 — Azure Virtual Desktop : session impossible
- [ ] N3 — Landing zone : structure des groupes d'administration et abonnements
- [ ] N3 — Azure Front Door / Application Gateway : 502

## Amazon Web Services (AWS)
- [ ] N2 — EC2 Auto Scaling : instances remplacées en boucle
- [ ] N2 — EFS : montage NFS en échec
- [ ] N3 — GuardDuty : traiter une alerte
- [ ] N3 — AWS Organizations : SCP qui bloque un déploiement
- [ ] N3 — Transit Gateway : routage entre VPC
- [ ] N3 — ECS / Fargate : tâche qui s'arrête aussitôt

## Google Cloud (GCP)
- [x] N2 — Cloud Storage : accès refusé à un bucket → GCP-007
- [x] N2 — Cloud SQL : connexion impossible → GCP-006
- [x] N3 — Cloud Run : service qui ne démarre pas → GCP-009
- [x] N3 — Workload Identity Federation pour la CI/CD → GCP-010
- [ ] N3 — VPC partagé : flux bloqué

## Middleware (MW)
- [x] N3 — RabbitMQ : file qui s'accumule / alarme mémoire → MW-011, MW-012
- [ ] N3 — Memcached : taux de succès faible
- [ ] N3 — Solr : index corrompu ou requêtes lentes
- [ ] N3 — Node.js en production : fuite mémoire et redémarrages (PM2, systemd)
- [ ] N3 — Kafka : partitions sous-répliquées

## Pare-feu (FW)
- [ ] N2 — Check Point : tracer un flux bloqué (fw ctl zdebug, SmartLog)
- [ ] N2 — Sophos Firewall : VPN SSL / IPsec nomade
- [ ] N2 — FortiGate : ZTNA et posture des postes (FortiClient EMS)
- [ ] N3 — FortiGate : SD-WAN avec plusieurs sites (ADVPN)
- [ ] N3 — Cisco FTD : migration ASA vers FTD
- [ ] N3 — Palo Alto : migration de règles par ports vers App-ID

## GLPI (GLPI)
- [x] N2 — Authentification LDAP / Active Directory dans GLPI → GLPI-011
- [x] N2 — Authentification SSO (SAML / OIDC) avec Entra ID → GLPI-012
- [x] N2 — Règles métier pour l'attribution automatique des tickets → GLPI-013
- [ ] N2 — SLA et OLA : configuration et escalade
- [ ] N2 — Formulaires de demande (catalogue de services GLPI 11)
- [ ] N2 — Webhooks GLPI 11 : notifier un outil externe
- [x] N2 — Sauvegarder et restaurer une instance GLPI → GLPI-014
- [ ] N3 — GLPI AI : comparer modèles locaux et cloud (qualité, coût, temps de réponse)
- [ ] N3 — Créer des tickets depuis les alertes de supervision (API)
