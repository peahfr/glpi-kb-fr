---
id: POSTE-021
titre: "Batterie de portable qui se décharge vite ou ne charge plus"
categorie: "Poste de travail Windows > Matériel"
niveau: N1
faq: false
mots_cles: [batterie, autonomie, ne charge plus, powercfg, battery report, usure batterie]
systemes: [Windows 10, Windows 11, PC portable]
references: ["https://learn.microsoft.com/windows-hardware/design/component-guidelines/powercfg-command-line-options"]
maj: 2026-12
---

## Symptômes

L'autonomie du portable a fortement baissé, ou l'icône indique « Branché, ne charge pas ».

## Diagnostic

Générer un rapport de batterie (invite de commandes) :

```cmd
powercfg /batteryreport /output "%USERPROFILE%\Desktop\batterie.html"
```

Comparer **Design capacity** (capacité d'origine) et **Full charge capacity** (capacité actuelle) : en dessous de 60 à 70 % de la capacité d'origine, la batterie est usée.

## Causes probables

- Usure normale (batterie de plus de 2 à 3 ans).
- Chargeur de puissance insuffisante (chargeur USB-C de téléphone, station d'accueil sous-dimensionnée).
- Mode de gestion de la batterie du constructeur qui limite la charge à 80 % (pour préserver la batterie).
- Application gourmande en arrière-plan (*Paramètres › Système › Alimentation et batterie › Utilisation de la batterie*).

## Résolution

1. Utiliser le chargeur d'origine (ou de puissance équivalente).
2. Vérifier l'outil du constructeur (Dell, HP, Lenovo) : mode de charge limitée, mise à jour du BIOS et du firmware de batterie.
3. Fermer ou désinstaller les applications gourmandes.
4. Batterie usée : demander un remplacement (garantie).

## Vérification

Le rapport montre une capacité cohérente et l'autonomie redevient normale.

## Escalader si

Batterie gonflée (coque déformée, pavé tactile soulevé) : **arrêter d'utiliser le portable** et le faire récupérer, risque d'incendie.
