---
id: NET-012
titre: "Wi-Fi lent ou instable dans une zone : couverture, interférences, itinérance"
categorie: "Réseau > Wi-Fi"
niveau: N2
faq: false
mots_cles: [Wi-Fi lent, couverture, interférences, canal, roaming, itinérance, RSSI, 2.4 GHz, 5 GHz, 6 GHz]
systemes: [Contrôleurs Wi-Fi (UniFi, Aruba, Cisco, Meraki)]
references: ["netsh wlan show interfaces"]
maj: 2026-12
---

## Symptômes

Connexion Wi-Fi lente, coupures en se déplaçant, salles de réunion où les visioconférences saccadent.

## Diagnostic

1. Côté poste : `netsh wlan show interfaces` → **Signal** (%), **Canal**, **BSSID** (borne utilisée), **Type de radio**.
2. Côté contrôleur : nombre de clients par borne, utilisation du canal, niveau de bruit, RSSI des clients, historique d'itinérance.
3. Repères : RSSI meilleur que -67 dBm pour la voix et la visio ; plus de 30-40 clients actifs sur une borne = saturation probable.

## Causes probables

- Couverture insuffisante (murs porteurs, borne éloignée, puissance mal réglée).
- Interférences : bornes voisines sur le même canal, beaucoup de réseaux en 2,4 GHz.
- Client « collant » qui reste accroché à une borne lointaine.
- Bornes saturées en salle de réunion ou en open space.

## Résolution

1. Privilégier le 5 GHz (et le 6 GHz si les postes le supportent) ; limiter le 2,4 GHz aux équipements qui en ont besoin.
2. Canaux : laisser le contrôleur optimiser (RRM) ou planifier des canaux non chevauchants ; largeur de canal 20/40 MHz en environnement dense plutôt que 80 MHz.
3. Ajuster la puissance (trop forte = cellules trop grandes et clients collants) ; définir un RSSI minimum.
4. Activer 802.11k/v/r pour faciliter l'itinérance (tester la compatibilité des vieux clients).
5. Ajouter des bornes après une étude de couverture (relevé terrain).
6. Mettre à jour les pilotes Wi-Fi des postes.

## Vérification

Signal supérieur à -67 dBm dans la zone et visioconférences stables.

## Escalader si

Zone structurellement mal couverte : étude de couverture et ajout de bornes (projet).
