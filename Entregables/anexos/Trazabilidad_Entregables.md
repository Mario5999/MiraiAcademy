# Trazabilidad de los ocho entregables académicos

La guía `Guia_Proyecto_Final_Bases_Datos.pdf` es la referencia de evaluación consultada.

| Entregable | Requisito académico | Archivo fuente del proyecto | Evidencia | Sección/anexo v2 | Estado |
|---|---|---|---|---|---|
| 1. Propuesta | Problema, objetivos, alcance | `Contexto/` y aplicación frontend/backend | Informe y funcionalidades verificables | Cap. 1; Matriz_Requisitos | Parcial: contexto institucional real no documentado |
| 2. Modelado | Conceptual, relacional, documental, grafo, diccionarios e integridad | DDL SQL, `001_collections.js`, constraints Cypher | Evidencias esquema y conteos | Cap. 2; diagramas; diccionarios; Matriz_Integridad | Implementado/documentado; detalles de propiedades Cypher por confirmar |
| 3. Arquitectura | Arquitectura y selección tecnológica | `docker-compose.yml`, FastAPI y drivers | README y código | Cap. 3 | Documentado |
| 4. Implementación | Scripts y puesta en marcha de tres motores | Scripts de inicialización | `arranque_limpio.txt`, archivos de introspección | Cap. 4 | Verificado en evidencia histórica |
| 5. Operaciones/consultas | Catálogo SQL, Mongo y Cypher | Repositorios y routers | Bitácoras Fase 4/5/6 | Cap. 5; `Catalogo_Consultas.md` | Parcial: no todas las sentencias cuentan con salida individual archivada |
| 6. Backend/API | REST, control y validaciones | `backend/app/routers`, schemas, services | OpenAPI y pruebas | Cap. 6; `Catalogo_API.md` | Implementado; respuestas exactas por despliegue |
| 7. Aplicación integrada | Escenario con modelos conectados | frontend + routers + drivers | Fase 5, Fase 6, Mongo/Neo evidencia | Cap. 7 | Verificado en escenario ficticio |
| 8. Pruebas/docs/despliegue | Evidencia de pruebas y reproducción | scripts/evidencia y README | 53/53 histórico, arranque limpio, métricas | Cap. 8; Matriz_Pruebas; Manual_Despliegue | Resultado histórico documentado; recursos de hardware incompletos |

La matriz no declara completo un entregable por su sola mención en el PDF. El alcance de "propuesta" depende de contexto académico proporcionado por el equipo y hay información faltante.
