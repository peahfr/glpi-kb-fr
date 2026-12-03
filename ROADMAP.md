# Feuille de route des fiches

Fiches prévues, par domaine. **Chaque ligne peut devenir une contribution** : ouvrez une issue « Nouvelle fiche » en indiquant le titre, ou proposez directement la fiche (voir [CONTRIBUTING.md](CONTRIBUTING.md)).

Légende : `N1` support utilisateurs · `N2` administration système/réseau · `N3` expertise, DevOps, cloud, sécurité.

## Comptes et accès (UTIL)
- [ ] N1 — Compte désactivé par erreur : réactivation et vérifications
- [ ] N1 — Changer son mot de passe depuis un poste Windows (Ctrl+Alt+Suppr)
- [ ] N2 — Utilisateur membre de trop de groupes : jeton Kerberos trop volumineux
- [ ] N2 — Comptes d'urgence (break glass) : création et surveillance
- [ ] N2 — Passer aux clés FIDO2 / passkeys pour la MFA
- [ ] N2 — Synchronisation des mots de passe AD → Entra ID en échec

## Poste de travail Windows (POSTE)
- [ ] N1 — Le PC ne s'allume plus / reste sur écran noir
- [ ] N1 — Batterie du portable qui se décharge très vite
- [ ] N1 — Navigateur lent ou envahi de publicités (extensions)
- [ ] N1 — Restaurer un fichier supprimé sur le poste (corbeille, historique OneDrive)
- [ ] N2 — Réinitialiser un poste à distance (Intune Fresh Start / Autopilot Reset)
- [ ] N2 — Windows Update : mise à jour de fonctionnalité bloquée (Windows 11 24H2/25H2)
- [ ] N2 — Applications Win32 Intune en échec d'installation (IME logs)
- [ ] N2 — Activation Windows en échec (KMS, abonnement)
- [ ] N2 — Démarrage lent : analyser avec l'Observateur d'événements (Diagnostics-Performance)

## Microsoft 365 (MSO)
- [ ] N1 — Outlook : la recherche ne trouve plus rien (index)
- [ ] N1 — Teams : réunion dont le son est haché (réseau, VPN)
- [ ] N1 — Teams : notifications absentes
- [ ] N1 — Partager un fichier OneDrive avec un externe
- [ ] N1 — Récupérer une version précédente d'un fichier Office
- [ ] N1 — Excel : liens vers d'autres classeurs cassés après migration SharePoint

## Impression et périphériques (IMP)
- [ ] N1 — Imprimer en sécurisé (badge, code PIN) sur un copieur
- [ ] N2 — Universal Print : mise en place et dépannage
- [ ] N2 — Déployer les imprimantes par Intune

## Windows Server et Active Directory (ADS)
- [ ] N2 — Créer une GPO de sécurité de base (mots de passe, verrouillage, audit)
- [ ] N2 — DFS Namespaces : un lien ne répond plus
- [ ] N2 — Serveur de fichiers : quotas et filtrage (FSRM)
- [ ] N2 — IIS : erreur 500.19 / pool d'applications arrêté
- [ ] N3 — Migrer les contrôleurs de domaine vers Windows Server 2025
- [ ] N3 — Relever le niveau fonctionnel de la forêt
- [ ] N3 — Désactiver NTLMv1 et SMBv1 sans casser la production
- [ ] N3 — Modèle de tiering AD et postes d'administration dédiés (PAW)
- [ ] N3 — Audit de sécurité AD (PingCastle, Purple Knight) : traiter les résultats

## Microsoft 365, Entra ID, Intune (ENTRA)
- [ ] N2 — Accès conditionnel : modèle de stratégies de base
- [ ] N2 — Intune : déployer une application Win32
- [ ] N2 — Intune : profils de configuration en conflit
- [ ] N2 — Exchange Online : règle de transport pour bannière « expéditeur externe »
- [ ] N2 — Teams Phone : un numéro n'est pas attribué / appels sortants impossibles
- [ ] N3 — Migrer de Entra Connect Sync vers Cloud Sync

## Réseau (NET)
- [ ] N2 — Remplacer un commutateur à l'identique (sauvegarde/restauration de configuration)
- [ ] N2 — Sauvegarder automatiquement la configuration des équipements (Oxidized, RANCID)
- [ ] N2 — QoS : prioriser la voix et la visio
- [ ] N3 — VRRP/HSRP : la passerelle virtuelle bascule en boucle
- [ ] N3 — DHCP snooping et Dynamic ARP Inspection
- [ ] N3 — NAC 802.1X filaire (MAB pour imprimantes et téléphones)
- [ ] N3 — SD-WAN : un site bascule sur le lien de secours
- [ ] N3 — FortiGate : SSL-VPN / IPsec dial-up : diagnostic
- [ ] N3 — IPv6 : préférer ou désactiver proprement

## Linux (LIN)
- [ ] N2 — Créer un service systemd pour une application maison
- [ ] N2 — Analyser un core dump
- [ ] N2 — Rejoindre un domaine Active Directory (realmd, SSSD)
- [ ] N2 — Chiffrement de disque LUKS : déverrouillage réseau (Clevis/Tang)
- [ ] N2 — Noyau qui panique au démarrage (revenir au noyau précédent)
- [ ] N2 — Sauvegarde de serveur avec Borg / Restic
- [ ] N3 — Analyser les performances avec perf et eBPF (bcc, bpftrace)

## Debian et Ubuntu (DEB)
- [ ] N2 — Créer un miroir APT local (apt-cacher-ng, aptly)
- [ ] N2 — Ubuntu Pro : activer ESM et Livepatch
- [ ] N2 — Cloud-init : déboguer la première configuration d'une VM

## Serveurs web et certificats (WEB)
- [ ] N2 — nginx : configurer un reverse proxy WebSocket
- [ ] N2 — Activer HTTP/2 et HTTP/3
- [ ] N2 — Certificat wildcard avec challenge DNS-01
- [ ] N2 — En-têtes de sécurité HTTP (CSP, HSTS, X-Frame-Options)
- [ ] N3 — WAF (ModSecurity/Coraza) : gérer les faux positifs

## Bases de données (BDD)
- [ ] N2 — MariaDB : réplication primaire/réplica cassée
- [ ] N2 — PostgreSQL : mettre à niveau une version majeure (pg_upgrade)
- [ ] N3 — PostgreSQL : haute disponibilité avec Patroni
- [ ] N3 — Redis Sentinel : bascule qui ne se fait pas
- [ ] N3 — SQL Server : base en mode suspect / journal de transactions plein

## Virtualisation et sauvegarde (VIRT)
- [ ] N2 — Proxmox Backup Server : vérification et restauration
- [ ] N2 — Proxmox : migration à chaud qui échoue
- [ ] N2 — Migrer des VM VMware vers Proxmox
- [ ] N2 — Hyper-V : réplication en erreur
- [ ] N3 — Ceph (Proxmox) : HEALTH_WARN / OSD down

## Conteneurs (DOCK)
- [ ] N3 — Podman rootless : services systemd (Quadlet)
- [ ] N3 — Scanner les images (Trivy) et corriger les vulnérabilités
- [ ] N3 — Traefik : certificat non généré / routeur non pris en compte

## Kubernetes (K8S)
- [ ] N3 — cert-manager : certificat bloqué en « Issuing »
- [ ] N3 — Velero : sauvegarde et restauration d'un namespace
- [ ] N3 — Kyverno / politiques d'admission : pod refusé
- [ ] N3 — Mettre à niveau un cluster kubeadm
- [ ] N3 — Cilium / Calico : diagnostiquer le réseau des pods
- [ ] N3 — Longhorn / stockage distribué : volume dégradé
- [ ] N3 — External Secrets Operator : secret non synchronisé

## CI/CD (CICD)
- [ ] N3 — GitLab : registre de conteneurs plein (politique de nettoyage)
- [ ] N3 — Signer les images et générer un SBOM (cosign, syft)
- [ ] N3 — Renovate / Dependabot : automatiser les mises à jour de dépendances
- [ ] N3 — Environnements de revue (review apps) éphémères
- [ ] N3 — Tekton / Argo Workflows : pipeline bloqué

## Infrastructure as Code (IAC)
- [ ] N3 — Terraform : structurer les environnements (modules, workspaces, Terragrunt)
- [ ] N3 — Terraform : migrer l'état vers un backend distant
- [ ] N3 — Ansible : tester ses rôles avec Molecule
- [ ] N3 — Packer : construire des images de VM standardisées

## Sécurité et réponse à incident (SEC)
- [ ] N2 — Microsoft Defender for Endpoint : intégrer un poste (onboarding)
- [ ] N2 — Analyser un fichier suspect sans risque (bac à sable)
- [ ] N2 — Wazuh : agent déconnecté / règles de détection
- [ ] N3 — Rechercher une compromission Active Directory (comptes, GPO, DCSync)
- [ ] N3 — Durcissement CIS / ANSSI d'un serveur Linux
- [ ] N3 — Gestion des comptes à privilèges (bastion, coffre)
- [ ] N3 — Exercice de crise cyber : préparer un scénario

## Supervision (SUP)
- [ ] N2 — Grafana : créer un tableau de bord d'exploitation utile
- [ ] N2 — Uptime Kuma : supervision externe des sites
- [ ] N2 — Envoyer les alertes vers GLPI (création automatique de tickets)
- [ ] N3 — OpenTelemetry : instrumenter une application
- [ ] N3 — Définir des SLO et des budgets d'erreur

## Microsoft Azure (AZ)
- [ ] N2 — Azure Arc : intégrer des serveurs sur site
- [ ] N2 — Azure Update Manager : correctifs planifiés des VM
- [ ] N2 — Azure Files : montage SMB impossible (port 445 bloqué)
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
- [ ] N2 — Cloud Storage : accès refusé à un bucket
- [ ] N2 — Cloud SQL : connexion impossible
- [ ] N3 — Cloud Run : service qui ne démarre pas
- [ ] N3 — Workload Identity Federation pour la CI/CD
- [ ] N3 — VPC partagé : flux bloqué

## Middleware (MW)
- [ ] N3 — RabbitMQ : file qui s'accumule / alarme mémoire
- [ ] N3 — Memcached : taux de succès faible
- [ ] N3 — Solr : index corrompu ou requêtes lentes
- [ ] N3 — Node.js en production : fuite mémoire et redémarrages (PM2, systemd)
- [ ] N3 — Kafka : partitions sous-répliquées

## GLPI (GLPI)
- [ ] N2 — Authentification LDAP / Active Directory dans GLPI
- [ ] N2 — Authentification SSO (SAML / OIDC) avec Entra ID
- [ ] N2 — Règles métier pour l'attribution automatique des tickets
- [ ] N2 — SLA et OLA : configuration et escalade
- [ ] N2 — Formulaires de demande (catalogue de services GLPI 11)
- [ ] N2 — Webhooks GLPI 11 : notifier un outil externe
- [ ] N2 — Sauvegarder et restaurer une instance GLPI
- [ ] N3 — GLPI AI : comparer modèles locaux et cloud (qualité, coût, temps de réponse)
- [ ] N3 — Créer des tickets depuis les alertes de supervision (API)
