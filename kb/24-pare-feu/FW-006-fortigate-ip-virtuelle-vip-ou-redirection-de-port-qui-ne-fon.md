---
id: FW-006
titre: "FortiGate : IP virtuelle (VIP) ou redirection de port qui ne fonctionne pas"
categorie: "Pare-feu > Fortinet FortiGate"
niveau: N2
faq: false
mots_cles: [FortiGate, VIP, IP virtuelle, DNAT, redirection de port, publication, port forwarding]
systemes: [FortiGate, FortiOS 7.x]
references: ["https://docs.fortinet.com"]
maj: 2026-12
---

## Symptômes

Un service interne publié sur Internet (serveur web, messagerie) n'est pas joignable depuis l'extérieur.

## Diagnostic

1. Objet VIP : `show firewall vip SRV-WEB` (IP externe, IP interne, ports, interface externe).
2. Règle : interface WAN → interface du serveur, **destination = l'objet VIP** (pas l'IP interne) en mode NAT par règle ; en mode *Central NAT*, les VIP se gèrent dans la table DNAT et la règle cible l'IP interne.
3. Debug flow sur l'IP externe (FW-001) : rechercher `DNAT` puis `Allowed by Policy`.

## Causes probables

- Règle créée avec l'IP interne au lieu de l'objet VIP (ou l'inverse en Central NAT).
- Port externe différent de celui attendu, ou option *port forwarding* non activée.
- Le serveur interne n'a pas le FortiGate comme passerelle (réponse perdue).
- Test fait depuis le LAN vers l'IP publique : le *hairpin* demande une règle supplémentaire.
- L'IP publique n'est pas routée vers le FortiGate par l'opérateur (ARP, IP secondaire).

## Résolution

```text
config firewall vip
    edit "VIP-SRV-WEB-HTTPS"
        set extip 203.0.113.20
        set mappedip "10.0.40.10"
        set extintf "wan1"
        set portforward enable
        set extport 443
        set mappedport 443
    next
end
```

Puis règle wan1 → dmz, destination `VIP-SRV-WEB-HTTPS`, service HTTPS, profils de sécurité adaptés, journalisation activée.

## Vérification

Test depuis une connexion externe (4G) ; le journal montre la règle et le DNAT.

## Escalader si

Le service à publier est sensible (RDP, administration) : ne pas publier, passer par le VPN (FW-005) ou un reverse proxy (FW-044).
