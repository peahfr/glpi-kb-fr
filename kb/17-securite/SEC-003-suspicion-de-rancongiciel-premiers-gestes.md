---
id: SEC-003
titre: "Suspicion de rançongiciel : premiers gestes"
categorie: "Sécurité et réponse à incident > Rançongiciel"
niveau: N1
faq: false
mots_cles: [rançongiciel, ransomware, fichiers chiffrés, extension inconnue, note de rançon, isoler poste, cellule de crise, ANSSI]
systemes: [Windows, serveurs de fichiers, toutes plateformes]
references: ["cybermalveillance.gouv.fr", "CERT-FR / ANSSI : rançongiciels"]
maj: 2026-12
---

## Symptômes

Fichiers renommés avec une extension inconnue et illisibles, fichier texte « LISEZ-MOI / HOW TO DECRYPT » sur le bureau ou dans les dossiers, fond d'écran modifié, suppression massive de fichiers sur un partage, alerte de l'antivirus/EDR.

## Diagnostic

Ne pas chercher à comprendre seul : **la rapidité de l'isolement est décisive**. Noter l'heure, le nom du poste, l'utilisateur, ce qui est affiché (photo de l'écran).

## Résolution

**Premiers gestes (N1, immédiatement)** :
1. **Isoler** le poste du réseau : débrancher le câble, couper le Wi-Fi. **Ne pas l'éteindre** (la mémoire contient des éléments utiles à l'enquête et parfois des clés).
2. Si l'EDR le permet : action d'**isolement** de l'appareil depuis la console.
3. Prévenir immédiatement le N2/N3 et le responsable sécurité par téléphone, pas seulement par ticket.
4. Ne pas payer, ne pas contacter les attaquants, ne pas supprimer la note de rançon.

**Ensuite (N2/N3, cellule de crise)** :
1. Identifier l'étendue : autres postes, serveurs, partages (fichiers modifiés récemment), comptes utilisés.
2. Couper si besoin les accès à grande échelle (VPN, partages, liaisons inter-sites, synchronisations OneDrive).
3. **Protéger les sauvegardes** : vérifier qu'elles sont intactes et les isoler (VIRT-010).
4. Désactiver les comptes compromis ; suspecter les comptes administrateurs.
5. Préserver les preuves (SEC-010), déposer plainte, signaler (ANSSI / CERT-FR, cybermalveillance.gouv.fr, assureur, CNIL si données personnelles).
6. Restaurer sur des systèmes **reconstruits ou assainis**, pas sur les machines infectées.

## Vérification

Propagation stoppée, périmètre connu, sauvegardes saines confirmées.

## Escalader si

Toujours : un rançongiciel est un incident majeur qui dépasse le support.
