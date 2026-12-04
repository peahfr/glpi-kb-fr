---
id: VIRT-014
titre: "VMware : certificats vCenter expirés, services qui ne démarrent pas"
categorie: "Virtualisation et sauvegarde > VMware vSphere"
niveau: N3
faq: false
mots_cles: [vCenter, certificat expiré, STS, certificate-manager, vCenter ne démarre pas, VMCA, Machine SSL]
systemes: [VMware vCenter Server 7 / 8]
references: ["https://knowledge.broadcom.com"]
maj: 2026-12
---

## Symptômes

L'interface vSphere Client ne s'ouvre plus, les connexions échouent avec des erreurs de jeton ou de certificat, ou les services de vCenter ne démarrent pas.

## Diagnostic

1. En SSH sur l'appliance vCenter (shell) : état des services `service-control --status --all`.
2. Lister les certificats et leur date d'expiration dans les magasins VECS :

```bash
for store in $(/usr/lib/vmware-vmafd/bin/vecs-cli store list); do
  echo "== $store"
  /usr/lib/vmware-vmafd/bin/vecs-cli entry list --store "$store" --text | grep -E "Alias|Not After"
done
```

3. Le certificat de signature **STS** n'apparaît pas dans cette liste : Broadcom fournit un script de vérification dédié dans sa base de connaissances.

## Résolution

1. **Snapshot** de l'appliance vCenter (à froid si possible) avant toute action.
2. Renouveler les certificats expirés avec l'outil intégré `/usr/lib/vmware-vmca/bin/certificate-manager` (options de régénération des certificats Machine SSL et solution users), en suivant la procédure Broadcom correspondant à la version.
3. Certificat STS expiré : appliquer le script de remplacement fourni par Broadcom.
4. Redémarrer les services : `service-control --stop --all && service-control --start --all`.
5. Planifier une alerte de supervision sur les dates d'expiration (SUP-006).

## Vérification

Tous les services sont démarrés et la connexion au vSphere Client fonctionne.

## Escalader si

Échec du renouvellement : restaurer le snapshot et ouvrir un dossier au support Broadcom.
