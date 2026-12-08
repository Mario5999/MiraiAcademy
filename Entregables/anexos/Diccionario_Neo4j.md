# Modelo de grafos - Neo4j

Script autoritativo: `Implementacion/neo4j/001_constraints.cypher`. La evidencia reporta Neo4j 5.26.32 Community. Las cinco constraints declaradas son unicidad para `Estudiante.usuario_id`, `Profesor.usuario_id`, `Curso.curso_id`, `Tema.tema_id` y `Tema.slug`. No fuerzan existencia de propiedades. No se declara constraint para relaciones.

## Diccionario de nodos

| Etiqueta | Propiedad de identidad | Tipo inferido | Obligatoria en constraint | Descripción |
|---|---|---|---|---|
| Estudiante | `usuario_id` | UUID string | Unicidad; no existencia | Nodo de identidad; no se asignan propiedades adicionales en los MERGE revisados |
| Profesor | `usuario_id` | UUID string | Unicidad; no existencia | Nodo de identidad docente |
| Curso | `curso_id`; `nombre`; `slug` | UUID/string/string | Solo `curso_id` es único; no se exige existencia | Datos de catálogo proyectados desde PostgreSQL |
| Tema | `tema_id`, `slug` | UUID/string | Unicidad en ambas; no existencia | Tema académico |

## Catálogo de relaciones

| Relación | Origen - destino | Cardinalidad | Propiedades conocidas | Uso |
|---|---|---|---|---|
| INSCRITO_EN | Estudiante - Curso | N:M | Identificadores proyectados | Matrícula |
| TRATA_SOBRE | Curso - Tema | N:M | No confirmadas en esquema | Temas de curso |
| INTERESADO_EN | Estudiante - Tema | N:M | Afinidad, si se almacena; revisar propiedades exactas antes de depender de ella | Recomendación |
| DOMINA_TEMA | Profesor - Tema | N:M | No confirmadas | Especialidad docente |
| PRERREQUISITO_DE | Tema - Tema | N:M dirigido | Sin propiedades documentadas en DDL | Dependencia curricular; la API evita ciclos |
| COLABORO_CON | Estudiante - Estudiante | Relación de pares simétrica por normalización de MERGE | `entrega_ids`, `veces_colaborado` | Red de coautoría derivada de entregas |

`COLABORO_CON` se consulta como vínculo sin depender de orientación semántica. La cardinalidad es muchos a muchos, no significa que un estudiante solo pueda colaborar con una persona.

## Consultas Cypher representativas

Las consultas siguientes reflejan operaciones del repositorio y se marcan como patrones de consulta; el conteo observado corresponde a la evidencia Fase 4/5, no a una ejecución independiente de estas sentencias en este documento.

```cypher
MATCH (e:Estudiante {usuario_id: $estudiante_id})-[:INSCRITO_EN]->(c:Curso)
RETURN c.curso_id, c.nombre
```

```cypher
MATCH (a:Estudiante {usuario_id: $estudiante_id})-[r:COLABORO_CON]-(b:Estudiante)
RETURN b.usuario_id, r.veces_colaborado, r.entrega_ids
```

```cypher
MATCH p=(t:Tema {tema_id: $tema_id})-[:PRERREQUISITO_DE*]->(previo:Tema)
RETURN p
```

Propiedades completas por cada nodo/relación y restricciones de dominio no están centralizadas en un esquema declarativo; deben consultarse en los repositorios Cypher de `backend/app` si se requiere ampliar el catálogo.
