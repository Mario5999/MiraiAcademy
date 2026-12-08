# Matriz de pruebas y resultados conservados

Resultado histórico del archivo `Implementacion/evidencia/validacion_integral.txt` fechado 7-dic-2026: 53 casos, 53 aprobados, 0 fallidos. No se ejecutó una nueva suite durante la elaboración de este informe.

| ID | Requisito | Criterio | Esperado | Observado | Estado/evidencia |
|---|---|---|---|---|---|
| TP-01..05 | Auth, catálogo y Outbox | Login, proyección y recuperación tras detener Neo4j | Cambio SQL persiste y grafo converge | 5 checks PASS | Histórico aprobado; `fase4_smoke.txt` |
| TP-06..11 | Archivos, pesos, coautoría, notas, recomendaciones | Válidos y casos fuera de política | Guardado/consulta correctos o rechazo definido | 6 checks PASS | `incremento2_smoke.txt` |
| TP-12..14 | Roles, deadline, compensación | Acceso ajeno, entrega vencida, fallo Mongo | 403/422 y archivo compensado | 3 checks PASS | `borde_fase4_smoke.txt` |
| TP-15..26 | UI por roles | Acciones visuales y descarga/entrega | 12 recorridos correctos | 12 checks PASS | `fase5_browser_smoke.txt` |
| TP-27..47 | Escritura integrada | 20 entregas + comprobación persistencia | 201 y evidencia Mongo/Neo4j | 21 checks PASS | JUnit/JSON latencia |
| TP-48..52 | Arranque limpio | Compose aislado, esquema y readiness | Stores vacíos con estructura inicial y API ready | 5 checks PASS | `arranque_limpio.txt` |
| TP-53 | Precondición | API y motores ready | HTTP 200 y dependencias OK | 1 check PASS | validación integral |

## Entorno documentado
Windows local, API en `127.0.0.1:8000`; Python 3.12+ según README; PostgreSQL 16.16, MongoDB 8.0.38, Neo4j 5.26.32 Community. La evidencia de latencia integrada contiene 20 peticiones secuenciales (media 52.72 ms, p50 52.9, p95 66.8, máximo 80.66). La Fase 6 registra 20 peticiones por ruta en una sola máquina sin concurrencia y con datos/caché calientes. CPU/RAM exactas y duración total de suite no se documentan de manera consolidada en la evidencia; quedan pendientes. Los 53 resultados son resultado histórico, no una nueva ejecución de revisión.
