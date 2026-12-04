---
id: VIRT-015
titre: "VMware : une migration vMotion échoue"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N2
faq: false
mots_cles: [vMotion, migration à chaud, vmkping, EVC, compatibilité CPU, MTU, VMkernel]
systemes: [VMware vSphere 7 / 8]
references: ["https://knowledge.broadcom.com"]
maj: 2026-12
---

## Symptômes

La migration d'une VM vers un autre hôte échoue (à la validation ou à 20 % / à mi-parcours), ou une mise en maintenance d'hôte reste bloquée.

## Diagnostic

1. Message d'erreur de la validation (compatibilité CPU, périphérique, stockage).
2. Réseau vMotion : sur chaque hôte, une interface VMkernel avec le service vMotion activé. Test depuis l'hôte source :

```text
vmkping -I vmk1 10.0.50.12
vmkping -I vmk1 -d -s 8972 10.0.50.12
```

(la seconde commande teste les trames jumbo de 9000 octets sans fragmentation, si cette MTU est configurée).

## Causes probables

- Processeurs de générations différentes sans **EVC** activé sur le cluster.
- Lecteur CD/ISO monté depuis un datastore local, ou périphérique USB attaché.
- MTU incohérente sur le chemin vMotion.
- Datastore non partagé entre les hôtes (utiliser alors une migration du stockage).

## Résolution

1. Déconnecter les ISO et périphériques locaux de la VM.
2. Activer EVC sur le cluster au niveau du plus ancien processeur (les VM doivent être redémarrées pour adopter le mode si elles tournent déjà à un niveau supérieur).
3. Corriger la MTU sur les vSwitches, les interfaces VMkernel et les commutateurs physiques.
4. Pour un stockage non partagé : migration combinée calcul + stockage.

## Vérification

La migration aboutit et la mise en maintenance de l'hôte évacue toutes les VM.

## Escalader si

Échecs aléatoires sur des VM très chargées en mémoire : vérifier la bande passante du réseau vMotion (10 Gb/s ou plus recommandé).
