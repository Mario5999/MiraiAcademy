# Modelo documental - MongoDB

Fuente de verdad estructural: `Implementacion/mongodb/001_collections.js`. Tres colecciones con validador `$jsonSchema`, nivel `strict` y acción `error`; no son claves foráneas hacia PostgreSQL.

| Colección | Propósito / identidad | Campos obligatorios principales | Estructuras opcionales y reglas | Índices declarados |
|---|---|---|---|---|
| `materiales` | Recursos de curso; `_id` ObjectId | `curso_id`, `creado_por_usuario_id`, `título`, `tipo`, `creado_en`, `estado` | `archivo` o `url` según `oneOf`; descripción puede ser string/null; UUID en referencias; archivos limitados a 10,000,000 bytes, MIME y extensiones permitidos | `(curso_id,estado,creado_en desc)` |
| `actividades` | Detalle variable; `_id` string UUID que coincide con `actividad.actividad_id` SQL | `_id`, `instrucciones`, `recursos`, `rúbrica`, `actualizado_en`, `version` | Arrays anidados de recursos y criterios; máximo de rúbrica numérico no menor que 0 | `(actualizado_en desc)` |
| `entregas` | Contenido y evidencias; `_id` ObjectId | `actividad_id`, `curso_id`, `coautores`, `entregado_en`, `archivos`, `estado_grafo`, `version` | `contenido`, `retroalimentacion`, `calificaciones`; coautores UUID únicos; estado de grafo pendiente/sincronizado/error | `(actividad_id,entregado_en desc)`, `(coautores)`, `(estado_grafo.estado,estado_grafo.actualizado_en)` |


## Diccionario de campos y estructuras anidadas

| Colección.ruta | Tipo BSON / forma | Requerido | Regla principal |
|---|---|---|---|
| materiales._id | ObjectId | No (generado por MongoDB) | Identidad del documento |
| materiales.curso_id | string UUID | Sí | Referencia lógica a `curso.curso_id` SQL |
| materiales.creado_por_usuario_id | string UUID | Sí | Referencia lógica de autor |
| materiales.título | string | Sí | Longitud 1-200 |
| materiales.descripción | string/null | No | Texto descriptivo |
| materiales.tipo | enum string | Sí | `archivo` o `enlace` |
| materiales.archivo | object/null | Condicional | Objeto si tipo archivo; requiere nombre_original, ruta_relativa, mime_type, peso_bytes |
| materiales.archivo.ruta_relativa | string | Si archivo | Ruta UUID con prefijo uploads y tipo de recurso permitido |
| materiales.archivo.mime_type | enum string | Si archivo | Lista MIME del validador |
| materiales.archivo.peso_bytes | int/long | Si archivo | 0-10,000,000 |
| materiales.url | string/null | Condicional | Obligatorio junto con archivo; string para enlace, null para archivo |
| materiales.creado_en | date | Sí | Fecha BSON |
| materiales.estado | enum string | Sí | `activo` o `archivado` |
| actividades._id | string UUID | Sí | Mismo ID que actividad SQL |
| actividades.instrucciones | string | Sí | Instrucciones de la actividad |
| actividades.recursos | array<object> | Sí | Cada elemento requiere título, tipo (archivo/enlace) y referencia |
| actividades.rúbrica | array<object> | Sí | Criterio y maximo requerido; descripción string/null opcional; máximo numérico >=0 |
| actividades.actualizado_en | date | Sí | Fecha BSON |
| actividades.version | int/long | Sí | >=1 |
| entregas._id | ObjectId | No (generado por MongoDB) | ID que se representa como `entrega_id` en SQL |
| entregas.actividad_id / curso_id | string UUID | Sí | Referencias lógicas, sin FK Mongo hacia SQL |
| entregas.coautores | array<string UUID> | Sí | Mínimo 1, elementos únicos |
| entregas.entregado_en | date | Sí | Fecha BSON |
| entregas.contenido | string/object/null | No | Texto, JSON variable o null |
| entregas.archivos | array<object> | Sí | Elementos con nombre_original, ruta_relativa, mime_type y peso_bytes |
| entregas.retroalimentacion | array<object> | No | Elementos con autor_usuario_id UUID, comentario y fecha |
| entregas.estado_grafo | object | Sí | estado, intentos y actualizado_en obligatorios; ultimo_error y version_proyectada opcionales/null |
| entregas.calificaciones | object/null | No | Espejo opcional; SQL sigue siendo la autoridad |
| entregas.version | int/long | Sí | >=1 |

## Reglas e integridad

Los validadores Mongo controlan tipos, campos requeridos, enums, patrones UUID/ruta, arrays únicos, límites de tamaño y la forma condicional archivo/enlace. El backend valida que curso/actividad/personas existan y que inscripción/rol permitan la operación. La calificación oficial se guarda en PostgreSQL; `calificaciones` es espejo documental. Los archivos binarios viven en `uploads/` del host, no dentro de Mongo.

## Ejemplos JSON de datos ficticios de evidencia

Ejemplo estructural abreviado basado en la evidencia local; se omiten datos personales y se usan valores representativos para campos narrativos:

```json
{"_id":"6b16f3e706506d91c3e82843","curso_id":"af17b818-8130-404f-a613-4e25bc011517","título":"Guía del proyecto","tipo":"archivo","archivo":{"nombre_original":"guia_proyecto.pdf","mime_type":"application/pdf","peso_bytes":210875},"url":null,"estado":"activo"}
```

```json
{"_id":"677c844e-f12d-4241-a67b-c244e0e7d8e2","instrucciones":"Instrucciones de actividad","recursos":[],"rúbrica":[{"criterio":"Criterio académico","maximo":10}],"version":1}
```

```json
{"_id":"6b16f3e906506d91c3e82845","actividad_id":"677c844e-f12d-4241-a67b-c244e0e7d8e2","curso_id":"af17b818-8130-404f-a613-4e25bc011517","coautores":["d41c1916-9b85-4aa9-9b92-c01f9729232b","98d521f6-4c43-432e-b7b4-ceb688c41877"],"estado_grafo":{"estado":"sincronizado","intentos":1},"version":1}
```

Los ejemplos son recortes documentales de la muestra ficticia local, no solicitudes API completas. No contienen credenciales ni contenido personal.
