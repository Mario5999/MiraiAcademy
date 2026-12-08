# Matriz de requisitos funcionales

Los IDs `MA-RF-nn` se crean para este informe; el sistema no expone identificadores de requisito en el código. **Verificado** significa respaldado por la evidencia listada, no certificación externa.

| ID | Requisito | Actor | Criterio de aceptación | Evidencia | Estado |
|---|---|---|---|---|---|
| MA-RF-01 | Registrar e iniciar sesión | Estudiante | Registro crea perfil y login emite JWT | `auth.py`; `validacion_integral.txt` | Verificado |
| MA-RF-02 | Administrar temas | Administrador | Crear/listar tema y configurar prerrequisito | `academic.py`, `insights.py`; Fase 5 | Verificado |
| MA-RF-03 | Crear y publicar cursos | Profesor | Curso publicado aparece en catálogo | `academic.py`; Fase 5 | Verificado |
| MA-RF-04 | Inscribir estudiante | Estudiante | Curso publicado y relación proyectada al grafo | Fase 4; `arranque_limpio.txt` | Verificado |
| MA-RF-05 | Administrar materiales | Profesor/estudiante inscrito | Archivo permitido se almacena y descarga con permiso | `resources.py`; incremento 2 | Verificado |
| MA-RF-06 | Crear actividad | Profesor | Datos maestros SQL y detalle documental Mongo | `resources.py`; incremento 2 | Verificado |
| MA-RF-07 | Entregar en equipo | Estudiante | Autores activos e inscritos; entrega persiste y proyecta colaboración | `submissions.py`; latencia integrada | Verificado |
| MA-RF-08 | Calificar entrega | Profesor asignado | Nota 0 a 10 por estudiante/actividad | `submissions.py`; incremento 2 | Verificado |
| MA-RF-09 | Recomendar cursos | Estudiante | Mostrar cursos usando interés/prerrequisito | `insights.py`; incremento 2 | Verificado |
| MA-RF-10 | Consultar colaboraciones | Profesor/estudiante | Consultar relaciones derivadas de entregas | Fase 5; Neo4j | Verificado |
| MA-RF-11 | Gestionar cuentas | Administrador | Cambiar estado de usuario con rol permitido | `academic.py`; Fase 5 | Verificado |
| MA-RF-12 | Recuperar proyecciones SQL | Worker/API | Reintentar evento pendiente y reflejarlo en Neo4j | `fase4_smoke.txt` | Verificado en el escenario registrado |

El alcance implementado es una plataforma académica local de demostración. No hay evidencia de despliegue institucional público, usuarios reales, analítica de calidad de recomendación o prueba de carga concurrente.
