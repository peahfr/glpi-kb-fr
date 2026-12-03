---
id: AWS-001
titre: "Instance EC2 injoignable (SSH/RDP en timeout)"
categorie: "Amazon Web Services > EC2"
niveau: N2
faq: false
mots_cles: [EC2, timeout SSH, groupe de sécurité, security group, NACL, table de routage, Internet Gateway, status checks, Reachability Analyzer]
systemes: [Amazon EC2, Amazon VPC]
references: ["aws ec2 describe-instance-status", "VPC Reachability Analyzer"]
maj: 2026-12
---

## Symptômes

Connexion SSH (22) ou RDP (3389) en timeout vers une instance EC2 « running ».

## Diagnostic

1. **Contrôles de statut** : `aws ec2 describe-instance-status --instance-ids i-0abc…` — échec *System* (matériel AWS) ou *Instance* (système invité : disque plein, noyau, réseau) ?
2. Capture d'écran / journal système de la console : `aws ec2 get-console-output --instance-id i-0abc… --latest`.
3. Chemin réseau, dans l'ordre :
   - **groupe de sécurité** : règle entrante pour votre IP et le port (*stateful*) ;
   - **NACL** du sous-réseau : entrant **et** sortant, y compris les ports éphémères 1024-65535 (*stateless*) ;
   - **table de routage** du sous-réseau : `0.0.0.0/0` vers une **Internet Gateway** (sous-réseau public) ;
   - IP publique ou Elastic IP présente ?
4. **VPC Reachability Analyzer** : analyse le chemin et indique le composant bloquant.

## Résolution

1. Préférer **Session Manager** (SSM) : aucun port entrant nécessaire (AWS-004, AWS-016).
2. Corriger la règle de groupe de sécurité pour la source exacte (jamais `0.0.0.0/0` sur 22/3389).
3. Corriger la NACL ou la route.
4. Échec de contrôle *System* : arrêter puis démarrer l'instance (elle change d'hôte physique ; l'IP publique non élastique change).
5. Échec *Instance* : corriger via la console série EC2 ou en détachant le volume racine (AWS-004).

## Vérification

Connexion établie (ou session SSM ouverte), contrôles de statut 2/2.

## Escalader si

Événement planifié ou incident AWS sur l'instance : *AWS Health Dashboard*.
