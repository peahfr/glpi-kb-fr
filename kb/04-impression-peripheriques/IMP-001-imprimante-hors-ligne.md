---
id: IMP-001
titre: "Imprimante « hors ligne »"
categorie: "Impression et périphériques > Imprimantes"
niveau: N1
faq: false
mots_cles: [imprimante hors ligne, offline, impression impossible, ping imprimante, file d'attente]
systemes: [Windows 10/11]
references: ["Get-Printer", "Test-NetConnection"]
maj: 2026-12
---

## Symptômes

L'imprimante apparaît « Hors ligne » dans Windows et les documents restent dans la file d'attente.

## Diagnostic

1. L'imprimante est-elle allumée, sans message d'erreur sur son écran (bourrage, papier, toner) ?
2. Les collègues peuvent-ils imprimer dessus ? Si non, problème côté imprimante ou réseau.
3. Joignabilité : `ping <IP-imprimante>` (IP visible sur l'écran de l'imprimante ou sur la page de configuration).
4. Port utilisé : `Get-Printer | Select Name, PortName, PrinterStatus`.

## Causes probables

- Imprimante en veille profonde ou adresse IP changée (DHCP sans réservation).
- Option « Utiliser l'imprimante hors connexion » cochée par erreur.
- Problème du serveur d'impression.

## Résolution

1. Ouvrir la file d'attente > menu **Imprimante** > décocher **Utiliser l'imprimante hors connexion**.
2. Éteindre/rallumer l'imprimante, vérifier le câble réseau ou le Wi-Fi de l'imprimante.
3. Si l'IP a changé : corriger le port (Propriétés de l'imprimante > **Ports**) et demander une **réservation DHCP** au N2.
4. Redémarrer le spouleur (IMP-002).

## Vérification

Une page de test s'imprime (Propriétés > **Imprimer une page de test**).

## Escalader si

L'imprimante ne répond pas au ping depuis plusieurs postes : N2 réseau ; serveur d'impression en cause : N2 système.
