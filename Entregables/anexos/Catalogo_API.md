# Catálogo de API REST

Fuente: routers FastAPI bajo `backend/app/routers/`; contrato generado localmente desde la app. Todos los endpoints usan HTTP en API local `127.0.0.1:8000`; los protegidos reciben `Authorization: Bearer <JWT>`. Los códigos de respuesta de validación manual dependen del escenario. La tabla agrupa prefijos para evitar sugerir rutas no implementadas.

| Método | Endpoint | Descripción | Rol | Motor(es) | Respuestas documentadas/esperadas |
|---|---|---|---|---|---|
| POST/GET | `/auth/registro`, `/auth/login`, `/auth/me` | Alta, token, perfil actual | Público/usuario autenticado | PostgreSQL | 201, 200, 401/422 |
| GET/POST | `/temas` | Listar/crear temas | Admin | PostgreSQL y proyección Neo4j | 200/201, 403, 422 |
| GET | `/catalogo/temas` | Temas públicos | Público | PostgreSQL | 200 |
| GET/POST | `/cursos` | Catálogo publicado/crear curso | Público/profesor | PostgreSQL | 200/201, 403/422 |
| POST | `/cursos/{course_id}/publicar` | Publicar curso | Profesor asignado | PostgreSQL + Outbox/Neo4j | 200, 403/404/409 |
| POST | `/cursos/{course_id}/inscribir` | Matricular estudiante | Estudiante | PostgreSQL + Outbox/Neo4j | 200/201, 403/404/409 |
| GET | `/cursos/{course_id}/estudiantes` | Ver inscritos autorizado | Usuario con acceso | PostgreSQL | 200, 403/404 |
| GET | `/profesores/me/cursos`, `/estudiantes/me/cursos` | Cursos del perfil | Profesor/estudiante | PostgreSQL | 200 |
| GET/PATCH | `/admin/usuarios`, `/admin/usuarios/{user_id}/estado` | Administración de cuentas | Admin | PostgreSQL | 200, 403/404/422 |
| POST/GET | `/cursos/{course_id}/materiales` | Crear/listar metadatos | Profesor/usuario inscrito | Mongo + archivos host | 201/200, 403/404/422 |
| GET | `/cursos/{course_id}/materiales/{material_id}/descargar` | Descarga protegida | Profesor/inscrito | Mongo + host | 200, 403/404 |
| POST/GET | `/cursos/{course_id}/actividades` | Crear/listar actividad | Profesor/usuario autorizado | PostgreSQL + Mongo | 201/200, 403/422 |
| POST | `/actividades/{activity_id}/publicar` | Publicar actividad | Profesor asignado | PostgreSQL + Mongo | 200, 403/404/422 |
| POST/GET | `/actividades/{activity_id}/entregas`, `/cursos/{course_id}/entregas` | Crear/consultar entregas | Estudiante/profesor asignado | SQL + Mongo + Neo4j | 201/200, 403/404/422/503 |
| POST/PATCH | `/entregas/{delivery_id}/calificar`, `/entregas/{delivery_id}/calificaciones/{student_id}` | Nota de equipo y ajuste individual | Profesor asignado | PostgreSQL + espejo Mongo vía Outbox | 200, 403/404/422 |
| PUT | `/estudiantes/me/intereses` | Afinidades temáticas | Estudiante | PostgreSQL + Neo4j | 200/422 |
| PUT | `/profesores/me/temas`, `/profesores/{professor_id}/temas` | Especialidades | Profesor/Admin | SQL + Neo4j | 200, 403/404/422 |
| PUT | `/temas/{topic_id}/prerrequisitos` | Mantener relación curricular | Admin | PostgreSQL + Neo4j | 200, 403/404/422 |
| GET | `/recomendaciones/cursos` | Recomendaciones explicables | Estudiante | Neo4j + SQL | 200, 401/403 |
| GET | `/cursos/{course_id}/colaboraciones`, `/estudiantes/me/colaboraciones` | Consultar red | Profesor autorizado/estudiante | Neo4j + SQL | 200, 403/404 |
| GET | `/health/live`, `/health/ready` | Estado proceso/dependencias | Público local | API / tres motores | 200; readiness informa dependencias |

OpenAPI generado describe respuestas comunes 200/201/422; códigos 401, 403, 404, 409 y 503 dependen de lógica de los routers. Ejemplo de autenticación: `POST /auth/login` recibe JSON de correo/contraseña y responde token Bearer; se omiten credenciales y tokens. La forma de respuesta exacta se consulta en `/docs` del entorno activo.

## Ejemplo de entrega (formato de formulario y respuesta del esquema)

`POST /actividades/{activity_id}/entregas` usa multipart/form-data: `coautores` es JSON serializado como texto, `contenido` es texto opcional y `archivos` acepta archivos opcionales. La petición siguiente ilustra el formato, con UUIDs de la muestra ficticia; el texto de contenido es demostrativo y no se afirma que sea una solicitud archivada:

```text
coautores=["d41c1916-9b85-4aa9-9b92-c01f9729232b","98d521f6-4c43-432e-b7b4-ceb688c41877"]
contenido=Entrega grupal de demostración
```

El esquema `SubmissionResponse` define el cuerpo exitoso (HTTP 201):

```json
{
  "entrega_id": "6b16f3e906506d91c3e82845",
  "actividad_id": "677c844e-f12d-4241-a67b-c244e0e7d8e2",
  "curso_id": "af17b818-8130-404f-a613-4e25bc011517",
  "coautores": [
    "d41c1916-9b85-4aa9-9b92-c01f9729232b",
    "98d521f6-4c43-432e-b7b4-ceb688c41877"
  ],
  "estado_grafo": "sincronizado",
  "version": 1
}
```

Los IDs y estado corresponden a la muestra ficticia consultada. El cuerpo JSON se presenta según el esquema Pydantic y la evidencia de persistencia; no se encontró una captura individual del cuerpo HTTP en los archivos de evidencia.
