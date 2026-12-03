---
id: NET-022
titre: "Capturer et analyser le trafic (tcpdump, Wireshark)"
categorie: "Réseau > Outils"
niveau: N2
faq: false
mots_cles: [tcpdump, Wireshark, capture réseau, pcap, filtre, pktmon, SPAN, analyse trafic]
systemes: [Linux, Windows, commutateurs]
references: ["man tcpdump", "pktmon (Windows)"]
maj: 2026-12
---

## Symptômes

Besoin de preuve : le paquet part-il ? arrive-t-il ? qui répond quoi ? (DHCP, DNS, TLS, application).

## Diagnostic

**Linux :**

```bash
tcpdump -ni eth0 host 10.0.0.25 and port 443
tcpdump -ni any port 67 or port 68 -vv                 # DHCP
tcpdump -ni eth0 -w /tmp/capture.pcap -C 100 -W 5      # fichiers tournants de 100 Mo, à ouvrir dans Wireshark
```

**Windows (sans installation)** :

```cmd
pktmon start --capture --pkt-size 0 -f C:\temp\capture.etl
pktmon stop
pktmon etl2pcap C:\temp\capture.etl -o C:\temp\capture.pcapng
```

**Commutateur** : port miroir (SPAN) vers un poste équipé de Wireshark.

Filtres Wireshark utiles : `ip.addr==10.0.0.25`, `tcp.flags.reset==1`, `tcp.analysis.retransmission`, `dns`, `tls.handshake`, `dhcp`.

## Résolution

Lecture des cas typiques :
- SYN sans réponse → filtrage ou hôte absent ;
- SYN puis RST → port fermé (rien n'écoute) ;
- nombreuses retransmissions → perte ou congestion (NET-018) ;
- échec de la négociation TLS → version/certificat (WEB-009).

## Vérification

La capture permet de localiser précisément où le flux échoue.

## Escalader si

Captures contenant des données personnelles ou des identifiants : les stocker et les partager avec précaution, les supprimer après analyse.
