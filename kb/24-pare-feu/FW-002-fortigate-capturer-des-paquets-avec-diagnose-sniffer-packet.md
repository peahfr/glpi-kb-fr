---
id: FW-002
titre: "FortiGate : capturer des paquets avec diagnose sniffer packet"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, sniffer, capture, diagnose sniffer packet, pcap, Wireshark, tcpdump]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Il faut prouver qu'un paquet arrive bien sur le pare-feu, ressort par la bonne interface, et qu'une réponse revient.

## Diagnostic

Syntaxe : `diagnose sniffer packet <interface> '<filtre>' <verbosité> <nombre> <horodatage>`.

```text
diagnose sniffer packet any 'host 10.0.30.25 and port 1433' 4 50 l
```

- `any` : toutes les interfaces ; la verbosité **4** affiche le nom de l'interface et le sens (`in`/`out`) ;
- verbosité **6** : contenu hexadécimal, convertible en pcap pour Wireshark ;
- `l` : heure locale ; `a` : horodatage absolu. `Ctrl+C` pour arrêter.

Depuis l'interface graphique (selon le modèle) : *Network > Diagnostics > Packet Capture*, qui produit directement un fichier pcap.

## Résolution

Lire la capture :
- **SYN entrant, pas de SYN sortant** : bloqué par le pare-feu → debug flow (FW-001) ;
- **SYN sortant, pas de SYN-ACK** : le serveur ne répond pas (service arrêté, pare-feu local, mauvaise passerelle) ;
- **SYN-ACK qui revient par une autre interface** : routage asymétrique (NET-015) ;
- **RST** du serveur : rien n'écoute sur le port.

## Vérification

L'échange complet SYN / SYN-ACK / ACK apparaît sur les interfaces d'entrée et de sortie.

## Escalader si

La capture montre des paquets corrects mais l'application échoue toujours : analyse applicative avec Wireshark (NET-022).
