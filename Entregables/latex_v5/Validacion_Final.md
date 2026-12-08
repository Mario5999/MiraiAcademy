# Validación final de Mirai Academy V5

## Resultado documental

- PDF generado: `Entregables/Informe_Final_MiraiAcademy_v5.pdf`.
- Fuente: `Entregables/latex_v5/main.tex` y archivos de `secciones/` y `figuras/`.
- Compilación completada con XeLaTeX y Biber, seguida de dos pasadas de XeLaTeX. El proceso termina sin error.
- El PDF tiene 28 páginas en total: portada y 27 páginas numeradas. Se renderizaron las páginas para revisión visual; se revisaron portada, resumen e índice, tabla MA-RF, modelos, capturas, Anexo B, Anexo C y bibliografía.
- El resumen y el índice ocupan páginas separadas. La tabla de requisitos conserva juntos los identificadores MA-RF. El índice dirige al Anexo B de repositorio y ejecución y al Anexo C de consultas. El PDF termina en la bibliografía, sin hoja en blanco.
- No hay referencias o citas sin resolver ni cajas de texto desbordadas en el registro final. Quedan dos advertencias `Underfull \hbox` en celdas angostas; se revisaron visualmente y no desplazan texto fuera de los márgenes.
- Los diagramas ER y Neo4j están en fuente TikZ, PDF y SVG. Los ocho entregables académicos tienen matriz de trazabilidad, con estados parciales donde falta evidencia.

## Correspondencia y límites

- El ER se contrastó con `Implementacion/postgresql/001_schema.sql`; enumera 12 tablas y distingue referencias lógicas de claves foráneas.
- El Anexo B incluye clonación, configuración local, Compose, verificación, arranque de FastAPI, URLs, semilla opcional y apagado; los comandos se contrastaron con los README y scripts del repositorio.
- Las direcciones de relaciones Neo4j y las consultas del Anexo C se cotejaron con `backend/app/routers/insights.py` y `backend/app/services/outbox.py`.
- Se mantienen como resultados históricos las 53 aprobaciones y las 20 muestras por ruta. La entrega integrada conserva promedio 52.72 ms, p50 52.90 ms, p95 66.80 ms y máximo 80.66 ms. No se ejecutó la suite de la aplicación al preparar V5.
- Conteos locales registrados el 7 de diciembre de 2026: PostgreSQL, 12 tablas y 41 filas; MongoDB, 3 colecciones y 4 documentos; Neo4j, 11 nodos y 13 relaciones. Son una instantánea, no una estimación de crecimiento.
- La guía del proyecto no exige dimensionar CPU/RAM o capacidad futura. Esos valores no se estiman; el entorno histórico tampoco conserva un registro suficientemente preciso de CPU, memoria y sistema operativo.

## Pendientes

El identificador de evaluación, la URL pública específica de evidencias, el hash Git asociado a las pruebas históricas y algunos datos académicos de portada requieren confirmación. El detalle está en `Pendientes_Confirmacion.md`.
