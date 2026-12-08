# Matriz de integridad entre motores

| ID | Regla | Motor responsable | Mecanismo | Prueba/evidencia |
|---|---|---|---|---|
| MI-01 | UUID único de usuario y entidades maestras | PostgreSQL | PK; algunas proyecciones Neo4j con unicidad | DDL; arranque limpio |
| MI-02 | Correo sin duplicados por mayúsculas/minúsculas | PostgreSQL | Índice único sobre `LOWER(correo)` | DDL; flujo auth |
| MI-03 | Inscripción estudiante/curso no duplicada | PostgreSQL | UNIQUE compuesto | DDL |
| MI-04 | Nota entre 0 y 10 | PostgreSQL | CHECK | DDL; incremento 2 |
| MI-05 | Peso entre 0 y 100 por actividad | PostgreSQL | CHECK | DDL; incremento 2 |
| MI-06 | Suma de pesos activos no mayor que 100 | Backend | Consulta y validación al publicar/editar | Incremento 2 |
| MI-07 | Rol autorizado/estado activo y vínculo curso | Backend + SQL fuente | Dependencias de autorización y consultas SQL | Fase 4, borde |
| MI-08 | Coautores activos e inscritos | Backend consultando PostgreSQL | Validación antes de insertar entrega | Fase 4/incremento 2 |
| MI-09 | Documento cumple forma definida | MongoDB | `$jsonSchema`, strict/error | `001_collections.js`; evidencia de arranque |
| MI-10 | Tamaño/MIME/extensión y autorización del archivo | Backend | Whitelist, inspección de contenido y límite 10,000,000 bytes | Incremento 2; borde |
| MI-11 | Tema no depende de ciclo | Backend | Recorrido de grafo antes de escribir prerrequisito | Incremento 2 |
| MI-12 | Proyección repetible sin duplicar colaboración | Backend + Neo4j | `MERGE`, IDs estables y normalización | Incremento 2: contador 1 |
| MI-13 | Evento SQL y cambio maestro atómicos | PostgreSQL/backend | Outbox dentro de transacción | Fase 4 recuperación |
| MI-14 | Recuperación de evento pendiente | Worker | Claim con bloqueo y reintento | Fase 4 |
| MI-15 | Fallo Mongo tras guardar archivo compensa el archivo | Backend/host | Eliminación compensatoria | Borde Fase 4 |
| MI-16 | Réplica de nota a Mongo eventualmente consistente | PostgreSQL + Outbox + Mongo | Evento y worker | Incremento 2 |
| MI-17 | Nota oficial | PostgreSQL | Tabla `calificacion`, UNIQUE por estudiante/actividad | DDL; incremento 2 |

La base no implementa transacción distribuida PostgreSQL-MongoDB-Neo4j. La consistencia entre modelos secundarios es eventual y depende de workers/reintentos. El espejo de notas Mongo no es autoridad. La regla de ciclo y coautoría es de backend, no una constraint nativa.
