---
id: AWS-004
titre: "Accès perdu à une instance EC2 (clé SSH perdue, mot de passe oublié)"
categorie: "Amazon Web Services > EC2"
niveau: N2
faq: false
mots_cles: [clé SSH perdue EC2, Session Manager, EC2 Instance Connect, console série EC2, détacher volume racine, EC2Rescue, mot de passe Windows EC2]
systemes: [Amazon EC2, AWS Systems Manager]
references: ["aws ssm start-session", "aws ec2-instance-connect send-ssh-public-key"]
maj: 2026-12
---

## Symptômes

La paire de clés SSH de l'instance est perdue, ou le mot de passe administrateur Windows est inconnu.

## Diagnostic

Quel accès alternatif est disponible ? Agent SSM et rôle d'instance (AWS-016), EC2 Instance Connect (AMI compatibles), console série EC2 (activée au niveau du compte).

## Résolution

**1. Session Manager** (le plus simple, si l'instance est gérée par SSM) :

```bash
aws ssm start-session --target i-0abc123
# puis ajouter une nouvelle clé publique dans ~/.ssh/authorized_keys de l'utilisateur
```

**2. EC2 Instance Connect** : pousse une clé temporaire (60 s) :

```bash
aws ec2-instance-connect send-ssh-public-key --instance-id i-0abc123 \
  --instance-os-user ec2-user --ssh-public-key file://~/.ssh/id_ed25519.pub
ssh ec2-user@<ip>
```

**3. Volume racine** (dernier recours) : arrêter l'instance, détacher le volume racine, l'attacher à une instance de secours de la même zone, le monter, corriger `authorized_keys` (ou, pour Windows, utiliser l'outil EC2Rescue / l'automatisation SSM `AWSSupport-ResetAccess`), réattacher en tant que volume racine, redémarrer. **Faire un instantané EBS avant.**

Ensuite : généraliser SSM (aucun port SSH ouvert, sessions journalisées) et stocker les secrets dans un coffre.

## Vérification

Connexion fonctionnelle avec la nouvelle clé ou le nouveau mot de passe.

## Escalader si

Instance avec stockage d'instance (*instance store*) : l'arrêt efface ces disques éphémères ; évaluer avant d'agir.
