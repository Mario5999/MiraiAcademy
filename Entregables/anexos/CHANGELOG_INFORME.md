# Cambios del informe Mirai Academy

## v2 — 7 de diciembre de 2026

- Se ampliaron los capítulos, anexos de requisitos, diccionarios, consultas, API, pruebas, despliegue y trazabilidad.
- Se conservaron los resultados históricos de 53 pruebas aprobadas y las métricas registradas de la entrega integrada.
- Se incorporaron diagramas SVG editables y el PDF v2, que se conserva como respaldo.

## v3 — 7 de diciembre de 2026

- Reorganizado el informe en nueve capítulos, Anexo A y una bibliografía; el índice usa una sola columna.
- Aplicado el estilo académico LaTeX con Latin Modern Roman, encabezado institucional, títulos negros, tablas `booktabs` y numeración automática.
- Portada actualizada con el profesor Horacio Irán Solís Cisneros y el periodo 2026.C3. El identificador de evaluación y la URL pública de evidencias quedan pendientes.
- Corregidos los rótulos de los diagramas y sus títulos internos; añadida una gráfica con las métricas agregadas del JSON de latencia, sin inventar observaciones individuales.
- Añadidos los códigos HTTP resumidos por grupo de rutas y comandos PowerShell de despliegue.
- Conservadas las 53 aprobaciones y la latencia p95 histórica de 66,80 ms. No se ejecutaron pruebas nuevas ni se modificaron datos de motores o código funcional.
- Conservado el informe original y el PDF v2. No hubo commit ni push.
- Generado `Informe_Final_MiraiAcademy_v3.pdf` de 16 páginas carta; las páginas se renderizaron e inspeccionaron visualmente. Las fuentes principales son Latin Modern Roman.

## v4 ? 7 de diciembre de 2026

- Recuperado el desglose histórico de 53 pruebas aprobadas y 0 fallidas; se indica que no se repitió la suite.
- Restituida la tabla de latencia de readiness, cursos, temas y entrega integrada (n=20 por ruta), con gráfica p50/p95.
- Reincorporadas ocho capturas PNG originales de Fase 5 y asociadas a las secciones funcionales.
- Ampliados los detalles comprobados de versiones, validadores, archivos, JWT/Argon2 y recuperación Outbox.
- Reconstruido y revisado visualmente el diagrama ER con las 12 tablas; corregidas las direcciones de las relaciones Neo4j.
- Actualizado el despliegue con Compose, volúmenes, puertos y límites host/contenedores; Outbox se documenta como tarea interna de FastAPI.
- Retirado el hash antiguo del checkout; la revisión Git exacta de las evidencias queda como no verificada.
- Conservadas V2 y V3; sin cambios al código funcional, bases de datos o volúmenes; sin pruebas nuevas.
- Compilado `Informe_Final_MiraiAcademy_v4.pdf`: 26 páginas tamaño carta. Se renderizaron y revisaron las 26 páginas; se corrigieron los cruces del diagrama ER y el ajuste de la tabla de trazabilidad.
- Pendientes académicos sin fuente verificable: identificador de evaluación y URL pública de evidencias. Hardware y revisión Git histórica tampoco están disponibles.
