---
id: MW-005
titre: "Tomcat / JVM : « java.lang.OutOfMemoryError »"
categorie: "Middleware, cache et messagerie > Serveurs d'applications Java"
niveau: N3
faq: false
mots_cles: [OutOfMemoryError, Java heap space, Metaspace, Xmx, Tomcat, JBoss, WildFly, heap dump, setenv.sh]
systemes: [Apache Tomcat 9/10/11, WildFly/JBoss EAP, OpenJDK 17/21]
references: ["jcmd", "jstat -gcutil"]
maj: 2026-12
---

## Symptômes

Application Java qui ralentit fortement puis plante, avec `java.lang.OutOfMemoryError: Java heap space` (ou `Metaspace`, `unable to create native thread`) dans `catalina.out` / `server.log`.

## Diagnostic

```bash
jcmd <PID> VM.flags | tr ' ' '\n' | grep -E "MaxHeapSize|MaxRAMPercentage"
jstat -gcutil <PID> 5s 6         # colonne O (old gen) proche de 100 % et FGC qui augmente = mémoire saturée
jcmd <PID> GC.heap_info
```

| Message | Cause |
|---|---|
| Java heap space | tas trop petit ou fuite mémoire |
| Metaspace | redéploiements à chaud répétés (fuite de classloaders), trop de classes |
| unable to create native thread | limite de threads/processus de l'OS (`ulimit -u`, LIN-026) ou mémoire native |
| GC overhead limit exceeded | le GC tourne en continu sans libérer |

## Résolution

1. Dimensionner le tas selon la RAM réelle (Tomcat : `bin/setenv.sh`) :

```bash
export CATALINA_OPTS="$CATALINA_OPTS -Xms2g -Xmx2g -XX:+HeapDumpOnOutOfMemoryError -XX:HeapDumpPath=/var/tmp"
```

   En conteneur : `-XX:MaxRAMPercentage=75` plutôt qu'une valeur fixe (K8S-005).
2. Fuite mémoire : analyser le *heap dump* (Eclipse MAT) et transmettre aux développeurs ; en attendant, redémarrage planifié.
3. Metaspace : éviter les redéploiements à chaud en production (redémarrer le serveur).
4. Mettre à jour le JDK et l'application (correctifs de fuites connues).

## Vérification

Occupation de la *old gen* stable dans le temps, plus d'OOM.

## Escalader si

Fuite confirmée dans le code : ticket aux développeurs avec le dump et l'analyse.
