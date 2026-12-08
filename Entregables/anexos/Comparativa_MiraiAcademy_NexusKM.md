# Comparativa documental: Mirai Academy y NexusKM

## Alcance y método
Se leyó el informe actual de Mirai Academy (16 páginas), el informe NexusKM de referencia (15 páginas), la guía de evaluación del proyecto y los artefactos fuente disponibles. NexusKM se usa como patrón de organización y profundidad documental. No se trasladan requisitos de negocio, resultados, integrantes ni metadatos académicos propios de ese sistema.

| Dimensión | NexusKM: rasgo estructural observado | Mirai actual | Acción aplicada en v2 |
|---|---|---|---|
| Organización | Propuesta, modelos, arquitectura, implementación, consultas, API, integración, pruebas/despliegue y anexos | Diez capítulos de visión general | Reorganizar a los nueve capítulos solicitados y anexos trazables |
| Modelo de datos | Capítulos por modelo, claves y reglas | Diagrama general de 12 tablas con detalle limitado | Añadir ER basado en DDL y diccionarios completos; separar Mongo y grafo |
| Implementación | Artefactos, inicialización y estados | Resumen de motores | Registrar scripts, versiones, Índices, restricciones y conteos de evidencia |
| Operaciones | Consultas numeradas y finalidad | Pocas consultas catalogadas | Anexar catálogo SQL/Mongo/Cypher y diferenciar verificado de ilustrativo |
| API | Rutas y responsabilidad | Rutas principales agrupadas | Catálogo derivado de routers y OpenAPI local |
| Integración | Escenario explicado paso a paso | Caso resumido | Detallar entrega de grupo, calificación y caminos de persistencia |
| Verificación | Conteo, cobertura, condiciones y límites | 53 aprobadas y métricas históricas | Preservar resultado histórico y declarar condiciones de medida |
| Presentación | Figuras/tablas y anexos ordenados | Contenido conciso | Identidad verde Mirai, Índice, figuras, tablas y PDF independiente v2 |
| Trazabilidad | Anexo de entregables académicos | Referencia resumida | Matriz contra los ocho entregables de la guía institucional |

## Plan ejecutado
1. Revisar íntegramente los PDFs, guía, repositorio, código y evidencia disponible.
2. Contrastar cada afirmación del informe con DDL, routers, Compose o bitácoras.
3. Crear anexos de requisitos, modelos, consultas, API, pruebas, despliegue y trazabilidad.
4. Preparar diagramas nativos SVG y ampliar el informe con explicación de resultados y límites.
5. Generar PDF v2 y revisar su estructura, texto y páginas.

## Pendientes identificados
En la revisión que produjo v2 faltaban nombre del profesor, identificador de evaluación y periodo académico. Para v3 se confirmaron el profesor Horacio Irán Solís Cisneros y el periodo 2026.C3; siguen pendientes el identificador de evaluación y la URL pública de evidencias. Los IDs MA-RF/S/D/Q/O son nomenclatura documental porque no existen identificadores preestablecidos en el proyecto. La medición de rendimiento sigue siendo exploratoria y de muestra pequeña.

## Actualización visual v3
La v2 conservaba títulos verdes y tablas corporativas. La versión v3 sustituye ese tratamiento por una composición académica LaTeX con Latin Modern Roman, títulos negros, tablas `booktabs` y una sola bibliografía. La comparación de la sección 1 y la inspección de las 16 páginas se documentan en `Entregables/latex/Comparacion_visual_NexusKM_MiraiAcademy.md`.


## Incorporación a V4

NexusKM sigue utilizándose exclusivamente para estructura y nivel documental. V4 conserva contenido, identidad visual verde y resultados de Mirai Academy, y recupera la evidencia histórica que se había quedado fuera de V3:

| Dimensión | Resolución en V4 | Estado comprobable |
|---|---|---|
| Pruebas | Desglose histórico de las siete fases que suman 53/53; no se repitió la suite | Documentado como resultado histórico |
| Rendimiento | Cuatro rutas, 20 observaciones secuenciales por ruta y gráfica p50/p95 | Valores recuperados de artefactos; carga exploratoria |
| Datos | Diagrama ER de 12 tablas contrastado con DDL; MongoDB y Neo4j por modelo; SVG y TikZ del ER | Diagramas editables; relaciones y rótulos revisados visualmente |
| Integración | Ocho capturas originales, flujo de entrega grupal y recuperación Outbox | Capturas y escenarios provenientes de evidencias existentes |
| Despliegue | Diagrama de Compose, puertos, volúmenes y límites entre contenedores y procesos del host | Contraste con Compose vigente |
| Presentación | PDF carta de 26 páginas; V3 se conserva sin sustituirlo | Páginas renderizadas e inspeccionadas |
| Metadatos faltantes | Identificador de evaluación, URL pública de evidencias, hardware y revisión Git exacta de las bitácoras | Pendientes; no inferidos |

El informe actualizado es `Entregables/Informe_Final_MiraiAcademy_v4.pdf`; la fuente y la validación visual están en `Entregables/latex_v4/`.
