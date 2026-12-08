# Catálogo de operaciones y consultas

Prefijos: `S` PostgreSQL, `D` MongoDB, `Q` Neo4j, `O` flujo del sistema. IDs creados para este documento; no están embebidos en la aplicación. Los ejemplos son consultas representativas de repositorios. **Observado** remite a bitácoras; cuando no hay salida puntual se marca no verificado.

| ID | Objetivo/motor | Parámetros y sentencia representativa | Resultado esperado/obtenido | Restricción/caso negativo | Evidencia |
|---|---|---|---|---|---|
| S01 | Inscripción - PostgreSQL | `SELECT estado FROM miraiacademy.inscripcion WHERE estudiante_id=%s AND curso_id=%s` | Una inscripción; estado real depende del registro | UNIQUE de pareja; sin curso publicado API rechaza | DDL + Fase 4 |
| S02 | Calificación - PostgreSQL | `INSERT ... ON CONFLICT (estudiante_id,actividad_id) DO UPDATE ...` (flujo de upsert) | Una nota oficial por alumno y actividad | Nota 0..10; professor debe estar asignado | incremento 2 |
| S03 | Outbox - PostgreSQL | `SELECT ... FROM outbox_evento WHERE estado='pendiente' ORDER BY proximo_intento_en,creado_en FOR UPDATE SKIP LOCKED` | Claim concurrente sin reclamar misma fila | Evento se procesa con retry | `outbox.py`, Fase 4 |
| D01 | Validar material - MongoDB | `db.materiales.findOne({_id:ObjectId(id)})` | Metadatos del recurso | Validador exige forma archivo/enlace | evidencia de Mongo y UI |
| D02 | Entrega por actividad - MongoDB | `db.entregas.find({actividad_id: uuid}).sort({entregado_en:-1})` | Lista de documentos para profesor | API filtra por permisos | incremento 2 |
| D03 | Recuperar proyecciones de entrega - MongoDB | `db.entregas.find({'estado_grafo.estado':{$in:['pendiente','error']}})` | Documentos que requieren proyección/reintento | No sincroniza por sí solo | `outbox.py`/worker |
| Q01 | Cursos inscritos - Neo4j | `MATCH (e:Estudiante {usuario_id:$id})-[:INSCRITO_EN]->(c:Curso) RETURN c` | Cursos del alumno | La identidad se vincula lógicamente con PostgreSQL | Fase 4 |
| Q02 | Red colaborativa - Neo4j | `MATCH (a:Estudiante {usuario_id:$id})-[r:COLABORO_CON]-(b:Estudiante) RETURN b,r` | Vecinos y evidencia de coautoría | MERGE idempotente | Fase 5/incremento 2 |
| Q03 | Prerrequisitos - Neo4j | `MATCH p=(t: Tema {tema_id:$id})-[:PRERREQUISITO_DE*]->(x) RETURN p` | Caminos previos | API evita ciclos | incremento 2 |
| O01 | Entrega grupal | SQL valida estado/inscripción - Mongo inserta - Neo4j proyecta; si proyección falla estado durable y retry | HTTP 201 en 20 muestras; 20 documentos y relaciones verificadas | autores activos, actividad abierta, contenido/archivo obligatorio | `latencia_entrega_integrada.json`, JUnit |
| O02 | Recuperar proyección | SQL actualiza + outbox; worker `SKIP LOCKED`, reintenta Neo4j | Relación `INSCRITO_EN` recuperada tras reinicio | Falla de motor deja pendiente | `fase4_smoke.txt` |

Los textos SQL/Mongo/Cypher anteriores sirven para explicar el patrón. No se atribuyen a una transcripción literal ejecutada salvo cuando la evidencia lo confirma. Consultas fuente exactas están en `backend/app` y los comandos declarativos en scripts de inicialización.
