# Estado de los motores y conteos observados

Se comparan dos ambientes distintos: el arranque limpio aislado registrado y la muestra local poblada observada el 7-dic-2026 mediante consultas de solo lectura. No son dos estados sucesivos del mismo volumen.

| Motor | Estado inicial (Compose aislado) | Estado poblado observado | Evidencia |
|---|---|---|---|
| PostgreSQL | 12 tablas y 3 roles; tablas de dominio sin filas | 12 tablas; 41 filas en total | `Implementacion/evidencia/arranque_limpio.txt`; `conteos_snapshot_2026-12-07.txt` |
| MongoDB | 3 colecciones validadas; 0 documentos | materiales 2, actividades 1, entregas 1; total 4 documentos | `arranque_limpio.txt`; `conteos_snapshot_2026-12-07.txt` |
| Neo4j | 5 constraints de unicidad; 0 nodos | 11 nodos y 13 relaciones | `arranque_limpio.txt`; `conteos_snapshot_2026-12-07.txt` |

La distribucion completa de PostgreSQL y relaciones Neo4j esta en el archivo de evidencia citado. Los volumenes de la muestra poblada no se limpiaron ni reiniciaron para esta revision.
