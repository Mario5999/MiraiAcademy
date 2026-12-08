# Matriz de contenido recuperado de V2 a V4

| Contenido exclusivo o ampliado en V2 | Fuente cotejada | Destino V4 | Estado |
|---|---|---|---|
| Versiones exactas y restricciones de los motores | V2 pp. 7, 19, 24; Compose, DDL e inicializadores | 2, 4 y diccionarios | Contrastado con configuracion local |
| PK/FK de las 12 tablas y referencias logicas | V2 pp. 4, 19; esquema PostgreSQL | 2.2 y diagramas ER TikZ/SVG | Reconstruido desde DDL |
| Direcciones de relaciones Neo4j | V2 pp. 4, 20; codigo Cypher del backend | 2.4 y diagrama de grafo | Direcciones cotejadas; colaboracion simetrica |
| Tipos/tamano de archivos y almacenamiento | V2 p. 19; README y validadores | 4, 6 y diccionario MongoDB | Maximo 10,000,000 bytes; verificado en docs/codigo |
| JWT, Argon2 y permisos | V2 p. 10; seguridad y routers | 6 | Contrastado con codigo/documentacion |
| Worker Outbox y recuperacion | V2 pp. 5-6, 22-23; servicio outbox.py | 3, 7 y 8 | Ciclo de 30 s, SKIP LOCKED y reintentos contrastados |
| Ejemplo ficticio de entrega/calificaciones | V2 p. 25 | 7.1 | Identificadores y notas citados como historicos |
| Desglose de 53 pruebas | V2 pp. 14, 26; reporte integral | 8.2 | 53 aprobadas, 0 fallidas; resultado historico, sin rerun |
| Promedio, p50, p95 y maximo de cuatro rutas | V2 pp. 14-15; logs y JSON de Fase 6 | 8.3 y grafica | Recuperado exactamente; n=20 y limites declarados |
| Recuperacion tras caida de Neo4j | V2 pp. 15, 22-23; Fase 4 smoke | 3 y 8.4 | Escenario historico controlado |
| Capturas de profesor, estudiante, administrador y movil | PNG de Fase 5 y capturas_limpias.txt | 7.1-7.3 | Ocho archivos originales, sin reemplazos ficticios |
| Despliegue, puertos y volumenes | V2 pp. 22-24; Docker Compose | 3 y 8.5; TikZ/SVG | Contrastado con el Compose vigente |
| Guia academica institucional | V2 p. 18; PDF de la guia | 1.1 y bibliografia | Titulo cotejado con portada/metadatos |

## Limites documentales

La revision Git exacta asociada a cada evidencia no quedo archivada de forma verificable; el hash del checkout anterior fue retirado. No se afirma que los UUID del ejemplo historico sigan presentes. El hardware exacto y las observaciones individuales de latencia no estan disponibles.
