# Diccionario de datos - PostgreSQL

Fuente: `Implementacion/postgresql/001_schema.sql`. DDL consultado de forma estática; contiene 12 tablas y 71 columnas. Referencias a MongoDB se marcan como lógicas, no como FK SQL.

| Tabla | Campo | Tipo | PK | FK | Nulabilidad | Restricción | Descripción |
|---|---|---|---|---|---|---|---|
| rol | rol_id | SMALLINT | Sí | No | No | PK; IDENTITY | Catálogo de roles disponibles. |
| rol | nombre | VARCHAR(32) | No | No | No | UNIQUE; CHECK: rol IN (Estudiante, Profesor, Administrador) | Catálogo de roles disponibles. |
| usuario | usuario_id | UUID | Sí | No | No | PK | Identidad, acceso y estado de la cuenta. |
| usuario | rol_id | SMALLINT | No | Sí -> rol.rol_id | No | FK -> rol.rol_id | Identidad, acceso y estado de la cuenta. |
| usuario | correo | VARCHAR(254) | No | No | No | índice único LOWER(correo) | Identidad, acceso y estado de la cuenta. |
| usuario | password_hash | VARCHAR(255) | No | No | No | - | Identidad, acceso y estado de la cuenta. |
| usuario | estado | VARCHAR(10) | No | No | No | CHECK: activo/inactivo; DEFAULT | Identidad, acceso y estado de la cuenta. |
| usuario | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Identidad, acceso y estado de la cuenta. |
| usuario | actualizado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Identidad, acceso y estado de la cuenta. |
| estudiante | usuario_id | UUID | Sí | Sí -> usuario.usuario_id | No | PK; FK -> usuario.usuario_id | Perfil de estudiante, extensión 1:1 de usuario. |
| estudiante | nombre | VARCHAR(120) | No | No | No | - | Perfil de estudiante, extensión 1:1 de usuario. |
| estudiante | apellido | VARCHAR(120) | No | No | No | - | Perfil de estudiante, extensión 1:1 de usuario. |
| estudiante | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Perfil de estudiante, extensión 1:1 de usuario. |
| profesor | usuario_id | UUID | Sí | Sí -> usuario.usuario_id | No | PK; FK -> usuario.usuario_id | Perfil de profesor, extensión 1:1 de usuario. |
| profesor | nombre | VARCHAR(120) | No | No | No | - | Perfil de profesor, extensión 1:1 de usuario. |
| profesor | apellido | VARCHAR(120) | No | No | No | - | Perfil de profesor, extensión 1:1 de usuario. |
| profesor | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Perfil de profesor, extensión 1:1 de usuario. |
| tema | tema_id | UUID | Sí | No | No | PK | Tema académico del catálogo. |
| tema | nombre | VARCHAR(160) | No | No | No | - | Tema académico del catálogo. |
| tema | slug | VARCHAR(180) | No | No | No | UNIQUE | Tema académico del catálogo. |
| tema | descripcion | TEXT | No | No | Sí | - | Tema académico del catálogo. |
| tema | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Tema académico del catálogo. |
| curso | curso_id | UUID | Sí | No | No | PK | Curso y su estado de publicación. |
| curso | nombre | VARCHAR(180) | No | No | No | - | Curso y su estado de publicación. |
| curso | slug | VARCHAR(200) | No | No | No | UNIQUE | Curso y su estado de publicación. |
| curso | descripcion | TEXT | No | No | Sí | - | Curso y su estado de publicación. |
| curso | estado | VARCHAR(20) | No | No | No | CHECK: borrador/publicado/archivado; DEFAULT | Curso y su estado de publicación. |
| curso | creado_por | UUID | No | Sí -> profesor.usuario_id | No | FK -> profesor.usuario_id | Curso y su estado de publicación. |
| curso | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Curso y su estado de publicación. |
| curso | actualizado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Curso y su estado de publicación. |
| profesor_curso | profesor_id | UUID | Sí (PK compuesta) | Sí -> profesor.usuario_id | No | PK compuesta; FK -> profesor.usuario_id | Asignación docente a curso. |
| profesor_curso | curso_id | UUID | Sí (PK compuesta) | Sí -> curso.curso_id | No | PK compuesta; FK -> curso.curso_id | Asignación docente a curso. |
| profesor_curso | asignado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Asignación docente a curso. |
| curso_tema | curso_id | UUID | Sí (PK compuesta) | Sí -> curso.curso_id | No | PK compuesta; FK -> curso.curso_id | Temas asociados al curso. |
| curso_tema | tema_id | UUID | Sí (PK compuesta) | Sí -> tema.tema_id | No | PK compuesta; FK -> tema.tema_id | Temas asociados al curso. |
| inscripcion | inscripcion_id | BIGINT | Sí | No | No | PK; IDENTITY | Matrícula de estudiante en curso. |
| inscripcion | estudiante_id | UUID | No | Sí -> estudiante.usuario_id | No | FK -> estudiante.usuario_id; UNIQUE (estudiante_id, curso_id) | Matrícula de estudiante en curso. |
| inscripcion | curso_id | UUID | No | Sí -> curso.curso_id | No | FK -> curso.curso_id; UNIQUE (estudiante_id, curso_id) | Matrícula de estudiante en curso. |
| inscripcion | estado | VARCHAR(20) | No | No | No | CHECK: activa/completada/baja; DEFAULT | Matrícula de estudiante en curso. |
| inscripcion | inscrito_en | TIMESTAMPTZ | No | No | No | DEFAULT | Matrícula de estudiante en curso. |
| inscripcion | actualizado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Matrícula de estudiante en curso. |
| actividad | actividad_id | UUID | Sí | No | No | PK | Actividad y parámetros académicos maestros. |
| actividad | curso_id | UUID | No | Sí -> curso.curso_id | No | FK -> curso.curso_id | Actividad y parámetros académicos maestros. |
| actividad | titulo | VARCHAR(200) | No | No | No | - | Actividad y parámetros académicos maestros. |
| actividad | fecha_limite | TIMESTAMPTZ | No | No | Sí | - | Actividad y parámetros académicos maestros. |
| actividad | ponderacion | NUMERIC(5,2) | No | No | No | CHECK: 0 <= valor <= 100 | Actividad y parámetros académicos maestros. |
| actividad | estado | VARCHAR(20) | No | No | No | CHECK: borrador/publicada/cerrada; DEFAULT | Actividad y parámetros académicos maestros. |
| actividad | estado_detalle_mongo | VARCHAR(20) | No | No | No | CHECK: pendiente/sincronizado/error; DEFAULT | Actividad y parámetros académicos maestros. |
| actividad | creado_por | UUID | No | Sí -> profesor.usuario_id | No | FK -> profesor.usuario_id | Actividad y parámetros académicos maestros. |
| actividad | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Actividad y parámetros académicos maestros. |
| actividad | actualizado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Actividad y parámetros académicos maestros. |
| calificacion | calificacion_id | BIGINT | Sí | No | No | PK; IDENTITY | Nota oficial por estudiante y actividad. |
| calificacion | estudiante_id | UUID | No | Sí -> estudiante.usuario_id | No | FK -> estudiante.usuario_id; UNIQUE (estudiante_id, actividad_id) | Nota oficial por estudiante y actividad. |
| calificacion | actividad_id | UUID | No | Sí -> actividad.actividad_id | No | FK -> actividad.actividad_id; UNIQUE (estudiante_id, actividad_id) | Nota oficial por estudiante y actividad. |
| calificacion | entrega_id | VARCHAR(24) | No | No | Sí | CHECK: NULL u ObjectId hexadecimal de 24 caracteres; Referencia lógica a ObjectId Mongo; no FK | Nota oficial por estudiante y actividad. |
| calificacion | nota | NUMERIC(4,2) | No | No | No | CHECK: 0 <= valor <= 10 | Nota oficial por estudiante y actividad. |
| calificacion | observaciones | TEXT | No | No | Sí | - | Nota oficial por estudiante y actividad. |
| calificacion | evaluado_por | UUID | No | Sí -> profesor.usuario_id | No | FK -> profesor.usuario_id | Nota oficial por estudiante y actividad. |
| calificacion | evaluado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Nota oficial por estudiante y actividad. |
| outbox_evento | evento_id | UUID | Sí | No | No | PK | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | tipo_evento | VARCHAR(120) | No | No | No | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | entidad_tipo | VARCHAR(60) | No | No | No | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | entidad_id | UUID | No | No | No | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | payload | JSONB | No | No | No | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | estado | VARCHAR(20) | No | No | No | CHECK: pendiente/procesando/procesado; DEFAULT | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | intentos | INTEGER | No | No | No | CHECK: valor >= 0; DEFAULT | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | proximo_intento_en | TIMESTAMPTZ | No | No | No | DEFAULT | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | procesando_desde | TIMESTAMPTZ | No | No | Sí | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | ultimo_error | TEXT | No | No | Sí | - | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | creado_en | TIMESTAMPTZ | No | No | No | DEFAULT | Evento SQL pendiente o procesado para proyecciones. |
| outbox_evento | procesado_en | TIMESTAMPTZ | No | No | Sí | - | Evento SQL pendiente o procesado para proyecciones. |

Índices secundarios explícitos: `ux_usuario_correo_ci` (único, `LOWER(correo)`); `ix_actividad_curso_estado` (`curso_id, estado`); `ix_outbox_pendiente` parcial (`proximo_intento_en, creado_en` WHERE `estado = pendiente`). Las PK y restricciones UNIQUE tienen Índices de soporte. La suma de ponderaciones activas se verifica en backend; no existe CHECK entre filas. `calificacion.entrega_id` usa formato ObjectId y no es FK relacional.
