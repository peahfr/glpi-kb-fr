---
id: POSTE-009
titre: "Écran externe non détecté ou station d'accueil qui ne fonctionne pas"
categorie: "Poste de travail Windows > Périphériques"
niveau: N1
faq: false
mots_cles: [écran externe, deuxième écran, station d'accueil, dock, USB-C, Thunderbolt, Win+P, pas de signal]
systemes: [Windows 10/11]
references: ["Win + P", "Paramètres > Système > Écran > Détecter"]
maj: 2026-12
---

## Symptômes

L'écran externe affiche « Pas de signal », seul l'écran du portable fonctionne, ou les périphériques branchés sur la station d'accueil (clavier, réseau) ne répondent plus.

## Diagnostic

1. Vérifier l'alimentation de l'écran et de la station (voyant allumé).
2. Vérifier la source sélectionnée sur l'écran (HDMI / DisplayPort).
3. Tester l'écran directement sur le portable sans la station, puis un autre câble.

## Causes probables

- Câble USB-C branché sur un port qui ne gère pas la vidéo.
- Firmware de station ou pilote graphique obsolète.
- Mode d'affichage réglé sur « Écran du PC uniquement ».

## Résolution

1. `Win + P` > **Étendre**.
2. **Paramètres** > **Système** > **Écran** > **Plusieurs écrans** > **Détecter**.
3. Débrancher la station du secteur 30 secondes, la rebrancher, puis reconnecter le portable.
4. Mettre à jour le pilote graphique et le firmware de la station (outil constructeur : Dell Command Update, Lenovo Vantage, HP Support Assistant…).
5. Utiliser le port USB-C/Thunderbolt marqué d'un symbole d'écran ou d'éclair.

## Vérification

Les deux écrans s'affichent après un redémarrage, avec la bonne résolution.

## Escalader si

La station ne fonctionne avec aucun portable : demande d'échange matériel.
