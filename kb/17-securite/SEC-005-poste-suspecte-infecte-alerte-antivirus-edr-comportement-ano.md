---
id: SEC-005
titre: "Poste suspecté infecté (alerte antivirus/EDR, comportement anormal)"
categorie: "Sécurité et réponse à incident > Postes de travail"
niveau: N2
faq: false
mots_cles: [poste infecté, malware, Microsoft Defender, EDR, analyse hors ligne, isolement, alerte antivirus, processus suspect]
systemes: [Windows 10/11, Microsoft Defender for Endpoint]
references: ["Start-MpScan", "Start-MpWDOScan"]
maj: 2026-12
---

## Symptômes

Alerte de l'antivirus ou de l'EDR, fenêtres publicitaires, navigateur détourné, processus inconnu très gourmand, connexions sortantes inhabituelles signalées par le pare-feu.

## Diagnostic

1. Lire l'alerte : nom de la menace, fichier, processus parent, action réalisée (bloquée / mise en quarantaine / **non corrigée**).
2. Console EDR : chronologie de l'appareil (processus lancés, connexions réseau, fichiers créés, persistance).
3. Le compte de l'utilisateur a-t-il des droits administrateur ? D'autres postes présentent-ils la même alerte ?

## Résolution

1. Menace **bloquée avant exécution** (téléchargement stoppé) : vérifier la chronologie, lancer une analyse complète, informer l'utilisateur.
2. Menace **exécutée ou non corrigée** :
   - **isoler** le poste (console EDR, ou débrancher du réseau) ;
   - réinitialiser le mot de passe de l'utilisateur depuis un **autre** poste et révoquer ses sessions ;
   - analyse hors ligne Defender (redémarre dans un environnement sain) : `Start-MpWDOScan` ;
   - en cas de doute sur l'assainissement : **réinstaller** le poste (plus sûr que le nettoyage).
3. Rechercher les indicateurs (hash, domaine, IP) sur le reste du parc depuis la console EDR.
4. Identifier le vecteur (mail, clé USB, site, logiciel piraté) pour corriger la cause.

## Vérification

Poste réinstallé ou analyse propre, aucun indicateur retrouvé ailleurs, utilisateur remis en service.

## Escalader si

Mouvements latéraux, outils d'administration détournés (PsExec, Mimikatz) ou compte administrateur utilisé : incident majeur.
