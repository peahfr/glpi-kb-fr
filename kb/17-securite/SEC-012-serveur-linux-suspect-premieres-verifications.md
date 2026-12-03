---
id: SEC-012
titre: "Serveur Linux suspect : premières vérifications"
categorie: "Sécurité et réponse à incident > Serveurs"
niveau: N3
faq: false
mots_cles: [serveur compromis, Linux suspect, cryptomineur, persistance, authorized_keys, crontab suspecte, processus caché, last]
systemes: [Debian, Ubuntu, RHEL]
references: ["man last", "man ss", "rkhunter / chkrootkit"]
maj: 2026-12
---

## Symptômes

CPU à 100 % par un processus au nom aléatoire, connexions sortantes inhabituelles, fichiers inconnus dans `/tmp` ou `/dev/shm`, connexions SSH réussies depuis des IP inconnues, alerte de l'hébergeur (abus, scan sortant).

## Diagnostic

À faire **sans rien modifier** (et idéalement en copiant les sorties hors du serveur) :

```bash
last -Faiw | head -30 ; lastb | head            # connexions réussies et échouées
who ; w
ss -tupan                                       # connexions et processus
ps auxwf --sort=-%cpu | head -30
ls -la /tmp /var/tmp /dev/shm
ls -l /proc/*/exe 2>/dev/null | grep deleted     # binaires supprimés encore en exécution
cat /root/.ssh/authorized_keys /home/*/.ssh/authorized_keys
crontab -l ; ls -la /etc/cron.* /var/spool/cron/crontabs/ 2>/dev/null
systemctl list-unit-files --state=enabled | head -50 ; systemctl list-timers
grep -E "Accepted" /var/log/auth.log | tail -30
```

Un binaire système modifié peut mentir : si la compromission est probable, les résultats ne sont pas fiables (rootkit).

## Résolution

1. Compromission probable : **isoler** le serveur (pare-feu/réseau), préserver les preuves (SEC-010).
2. Identifier le vecteur : service exposé vulnérable (SEC-008), mot de passe faible SSH (SEC-007), application web (CMS non à jour), clé SSH volée.
3. **Reconstruire** le serveur à partir d'une base saine et restaurer les données vérifiées, plutôt que nettoyer.
4. Changer tous les secrets présents sur le serveur (clés SSH, mots de passe de base, clés API) et vérifier les autres serveurs accessibles depuis celui-ci.

## Vérification

Serveur reconstruit, vecteur corrigé, secrets renouvelés, aucune trace sur les autres machines.

## Escalader si

Serveur contenant des données personnelles ou point d'entrée vers d'autres systèmes : incident majeur.
