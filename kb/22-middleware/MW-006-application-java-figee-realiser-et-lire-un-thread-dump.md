---
id: MW-006
titre: "Application Java figée : réaliser et lire un thread dump"
categorie: "Middleware, cache et messagerie > Serveurs d'applications Java"
niveau: N3
faq: false
mots_cles: [thread dump, jstack, jcmd Thread.print, application figée, BLOCKED, deadlock, pool de connexions épuisé, Tomcat threads]
systemes: [OpenJDK 17/21, Tomcat, WildFly/JBoss]
references: ["jcmd <PID> Thread.print"]
maj: 2026-12
---

## Symptômes

L'application Java ne répond plus (requêtes qui s'accumulent) sans planter ni consommer beaucoup de CPU.

## Diagnostic

Prendre **3 thread dumps espacés de 10 secondes** (pour distinguer un état bloqué d'un état passager), avec l'utilisateur qui exécute la JVM :

```bash
for i in 1 2 3; do sudo -u tomcat jcmd <PID> Thread.print > /var/tmp/threads_$i.txt; sleep 10; done
```

(Alternative : `jstack <PID>` ou `kill -3 <PID>` qui écrit le dump dans la sortie standard de la JVM.)

Lecture :
- `Found one Java-level deadlock` → interblocage (affiché en fin de dump).
- Beaucoup de threads `http-nio-8080-exec-*` en **WAITING** sur `getConnection` d'un pool (HikariCP, DBCP) → **pool de connexions épuisé** (requêtes lentes ou connexions non rendues).
- Threads **BLOCKED** sur le même verrou → contention.
- Threads en `RUNNABLE` dans des appels réseau (`socketRead0`) → service externe qui ne répond pas (pas de délai d'expiration configuré).

## Résolution

1. Débloquer en urgence par un redémarrage, **après** avoir pris les dumps.
2. Pool épuisé : trouver les requêtes lentes (BDD-003), ajuster la taille du pool, détecter les fuites (`leakDetectionThreshold` de HikariCP).
3. Appels externes : configurer des délais de connexion et de lecture.
4. Interblocage : transmettre le dump aux développeurs.

## Vérification

Après correction, nombre de threads actifs normal et temps de réponse stables.

## Escalader si

Problème applicatif identifié dans le dump : ticket aux développeurs avec les trois dumps.
