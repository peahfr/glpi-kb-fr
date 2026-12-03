---
id: AWS-016
titre: "Systems Manager : l'instance n'apparaît pas comme « gérée »"
categorie: "Amazon Web Services > EC2"
niveau: N2
faq: false
mots_cles: [SSM, Systems Manager, instance non gérée, SSM Agent, AmazonSSMManagedInstanceCore, Session Manager, Fleet Manager, points de terminaison ssm]
systemes: [AWS Systems Manager, Amazon EC2]
references: ["aws ssm describe-instance-information", "AWSSupport-TroubleshootManagedInstance"]
maj: 2026-12
---

## Symptômes

L'instance est absente de **Fleet Manager** / Session Manager ; « Instance not connected » au lancement d'une session ; Patch Manager ne la voit pas.

## Diagnostic

```bash
aws ssm describe-instance-information --query "InstanceInformationList[].{id:InstanceId,ping:PingStatus,agent:AgentVersion}" --output table
```

Trois conditions sont nécessaires :
1. **SSM Agent** installé et démarré (présent par défaut sur Amazon Linux, Ubuntu et Windows AWS récents) : `systemctl status amazon-ssm-agent` (ou `snap.amazon-ssm-agent.amazon-ssm-agent` sur Ubuntu).
2. **Rôle d'instance** avec la politique `AmazonSSMManagedInstanceCore` (ou la *Default Host Management Configuration* activée).
3. **Réseau** sortant HTTPS vers `ssm`, `ssmmessages`, `ec2messages` (NAT ou points de terminaison VPC d'interface).

## Résolution

1. Attacher un profil d'instance avec la politique requise (pas besoin de redémarrer ; redémarrer l'agent accélère la prise en compte).
2. Installer/démarrer l'agent ; journaux : `/var/log/amazon/ssm/amazon-ssm-agent.log`.
3. Ajouter les points de terminaison VPC `com.amazonaws.<region>.ssm`, `.ssmmessages`, `.ec2messages` pour les sous-réseaux sans Internet.
4. Automatisation **AWSSupport-TroubleshootManagedInstance** pour un diagnostic guidé.

## Vérification

L'instance apparaît avec `PingStatus: Online` et une session Session Manager s'ouvre.

## Escalader si

Serveurs sur site à gérer par SSM : activation hybride (instances `mi-…`) à mettre en place.
