---
id: AZ-001
titre: "VM Azure injoignable en RDP ou SSH"
categorie: "Microsoft Azure > Machines virtuelles"
niveau: N2
faq: false
mots_cles: [VM Azure, RDP impossible, SSH impossible, NSG, diagnostics de démarrage, console série, Network Watcher, IP flow verify]
systemes: [Azure Virtual Machines]
references: ["az vm boot-diagnostics get-boot-log", "Network Watcher > Vérification du flux IP"]
maj: 2026-12
---

## Symptômes

Connexion RDP (3389) ou SSH (22) en timeout vers une VM Azure qui semble « En cours d'exécution ».

## Diagnostic

1. **Diagnostics de démarrage** (portail > VM > Aide > Diagnostics de démarrage) : capture d'écran de la console. La VM est-elle bloquée au démarrage, en mise à jour, en mode d'urgence ?
2. **Network Watcher > Vérification du flux IP** depuis votre IP vers la VM : quel NSG/règle bloque ?
3. Règles **NSG** effectives (VM > Réseau > Règles de sécurité effectives) au niveau carte réseau **et** sous-réseau.
4. Route effective (table de routage vers une appliance de pare-feu ?), Azure Firewall.
5. Accès prévu par **Azure Bastion** ou VPN plutôt que par IP publique ?

## Causes probables

- NSG qui n'autorise pas votre IP source, ou accès supprimé volontairement (bonne pratique : pas de RDP/SSH exposé).
- Pare-feu du système invité, service SSH/RDP arrêté, disque plein, fstab cassé (LIN-007).
- Route par défaut vers un pare-feu qui bloque le retour.

## Résolution

1. Utiliser **Azure Bastion** ou l'accès juste-à-temps (JIT) de Defender for Cloud plutôt qu'ouvrir un port à Internet.
2. Corriger la règle NSG pour la source précise.
3. Accès au système sans réseau : **console série** (VM > Aide > Console série) ou **Exécuter la commande** (`az vm run-command invoke`) pour corriger le pare-feu invité ou relancer le service.
4. Identifiants perdus : AZ-006.
5. Système qui ne démarre plus : `az vm repair create` (VM de réparation qui monte le disque) puis `az vm repair restore`.

## Vérification

Connexion établie via Bastion/VPN ou la source autorisée.

## Escalader si

Plateforme Azure en cause : consulter *Resource Health* de la VM et *Service Health*.
