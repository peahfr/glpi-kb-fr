---
id: VIRT-012
titre: "Cloner une VM Windows correctement (Sysprep)"
categorie: "Virtualisation et sauvegarde > Modèles et clones"
niveau: N2
faq: false
mots_cles: [sysprep, clone Windows, modèle de VM, SID dupliqué, generalize, template, OOBE]
systemes: [Windows Server 2016+, Windows 10/11, VMware, Proxmox, Hyper-V]
references: ["C:\\Windows\\System32\\Sysprep\\sysprep.exe"]
maj: 2026-12
---

## Symptômes

Des VM clonées sans préparation posent problème : même nom, même identifiant WSUS (ADS-014), conflits dans les outils de gestion, agents de sécurité/supervision qui se confondent.

## Diagnostic

Une VM Windows destinée à servir de **modèle** doit être généralisée avec Sysprep avant d'être clonée.

## Résolution

1. Préparer la VM modèle : mises à jour, logiciels communs, **sans** la joindre au domaine et sans agents qui génèrent un identifiant unique à l'installation (ou les réinitialiser selon la documentation de l'éditeur).
2. Généraliser et éteindre :

```cmd
C:\Windows\System32\Sysprep\sysprep.exe /generalize /oobe /shutdown
```

   (Ajouter `/unattend:C:\unattend.xml` pour automatiser la configuration au premier démarrage.)
3. Convertir la VM en **modèle** dans l'hyperviseur ; ne plus la démarrer telle quelle.
4. À chaque déploiement : cloner, démarrer (l'OOBE s'exécute), renommer, joindre au domaine.
5. Pour des déploiements fréquents : spécifications de personnalisation (VMware), cloud-init (Proxmox avec Linux), ou outils d'automatisation (IAC).

## Vérification

Chaque clone a son propre nom et apparaît séparément dans WSUS, l'antivirus et la supervision.

## Escalader si

Sysprep échoue (applications Store provisionnées, « Sysprep n'a pas pu valider votre installation ») : consulter `C:\Windows\System32\Sysprep\Panther\setupact.log`.
