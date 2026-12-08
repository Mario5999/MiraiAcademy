from pathlib import Path

OUT = Path(__file__).parent


def texto_es(s):
    replacements = {
        'Modelo conceptual comun': 'Modelo conceptual com\u00fan',
        'perfil academico': 'perfil acad\u00e9mico',
        'publicacion, docentes': 'publicaci\u00f3n, docentes',
        'catalogo, prerrequisitos': 'cat\u00e1logo, prerrequisitos',
        'rubrica': 'r\u00fabrica',
        'coautores, evaluacion': 'coautores, evaluaci\u00f3n',
        'inscripcion N:M': 'inscripci\u00f3n N:M',
        'referencias logicas': 'referencias l\u00f3gicas',
        'UUIDs logicos': 'UUIDs l\u00f3gicos',
        'proyeccion COLABORO_CON': 'proyecci\u00f3n COLABORO_CON',
        'limites de ejecucion': 'l\u00edmites de ejecuci\u00f3n',
        'matriculas': 'matr\u00edculas',
        'red de colaboracion': 'red de colaboraci\u00f3n',
        'Recuperacion Outbox': 'Recuperaci\u00f3n Outbox',
    }
    for old, new in replacements.items():
        s = s.replace(old, new)
    return s


def diagram(title, boxes, links, width=1100, height=620):
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        '<defs><marker id="a" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto"><path d="M0 0 L0 6 L9 3z" fill="#75968b"/></marker></defs>',
        f'<rect width="100%" height="100%" fill="white"/><text x="{width/2}" y="38" text-anchor="middle" font-family="Arial" font-size="24" font-weight="bold" fill="#111111">{texto_es(title)}</text>',
    ]
    for x1, y1, x2, y2, label in links:
        parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#75968b" stroke-width="2" marker-end="url(#a)"/><text x="{(x1+x2)/2}" y="{(y1+y2)/2-5}" text-anchor="middle" font-family="Arial" font-size="13" fill="#61736d">{texto_es(label)}</text>')
    for x, y, w, h, heading, lines, fill in boxes:
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{fill}" stroke="#16866f" stroke-width="2"/><text x="{x+w/2}" y="{y+27}" text-anchor="middle" font-family="Arial" font-size="17" font-weight="bold" fill="#111111">{texto_es(heading)}</text>')
        for i, line in enumerate(lines):
            parts.append(f'<text x="{x+12}" y="{y+52+i*19}" font-family="Arial" font-size="13" fill="#20312d">{texto_es(line)}</text>')
    return '\n'.join(parts + ['</svg>'])


M, B, G = '#e7f4ef', '#eaf1fb', '#fff2d9'
SPECS = {
    'modelo_conceptual.svg': ('Modelo conceptual comun del dominio', [(50,110,200,100,'Usuario',['rol, estado'],M),(330,90,200,100,'Estudiante',['perfil academico'],B),(720,90,200,100,'Profesor',['perfil docente'],B),(330,280,200,100,'Curso',['publicacion, docentes'],M),(720,280,200,100,'Tema',['catalogo, prerrequisitos'],G),(720,460,200,100,'Actividad',['instrucciones, rubrica'],B),(330,460,200,100,'Entrega y nota',['coautores, evaluacion'],G),(50,460,200,100,'Material',['recurso del curso'],M)], [(250,160,330,140,'perfil 1:1'),(250,160,720,140,'perfil 1:1'),(530,190,430,280,'inscripcion N:M'),(820,190,530,280,'docencia'),(530,330,720,330,'temas N:M'),(530,330,720,460,'actividad'),(720,560,530,510,'entregas'),(330,380,250,460,'material'),(820,320,820,280,'prerrequisito entre temas')]),
    'modelo_relacional_er.svg': ('Modelo relacional PostgreSQL: claves y relaciones', [(40,100,190,100,'rol',['PK rol_id'],M),(290,100,190,100,'usuario',['PK usuario_id','FK rol_id'],B),(40,270,190,100,'estudiante',['PK/FK usuario_id'],B),(290,270,190,100,'profesor',['PK/FK usuario_id'],B),(540,270,190,100,'curso',['PK curso_id','FK creado_por'],M),(790,100,190,100,'tema',['PK tema_id','UNIQUE slug'],G),(540,100,190,100,'profesor_curso',['PK/FK profesor_id','PK/FK curso_id'],G),(790,270,190,100,'curso_tema',['PK/FK curso_id','PK/FK tema_id'],G),(40,450,190,100,'inscripcion',['PK id','FK alumno/curso'],G),(290,450,190,100,'actividad',['PK actividad_id','FK curso/profesor'],B),(540,450,190,100,'calificacion',['PK id','FK alumno/actividad'],G),(790,450,190,100,'outbox_evento',['PK evento_id','entidad_id UUID'],B)], [(230,150,290,150,'1:N'),(135,200,135,270,'1:1'),(385,200,385,270,'1:1'),(480,320,540,320,'N:M puente'),(730,320,790,320,'N:M puente'),(135,370,135,450,'1:N'),(635,370,385,450,'1:N'),(480,500,540,500,'1:N')]),
    'modelo_mongodb.svg': ('Colecciones MongoDB y referencias logicas', [(50,150,270,170,'materiales',['ObjectId; curso UUID','archivo embebido'],M),(415,150,270,170,'actividades',['_id = actividad_id SQL','recursos y rubrica'],B),(780,150,270,210,'entregas',['ObjectId; UUIDs logicos','coautores; estado_grafo','calificaciones espejo'],G),(415,440,270,100,'PostgreSQL',['autoridad de datos'],M),(780,440,270,100,'Neo4j',['proyeccion COLABORO_CON'],B)], [(415,220,320,220,'UUID compartido'),(550,320,550,440,'actividad SQL'),(915,360,915,440,'coautores')]),
    'modelo_neo4j.svg': ('Grafo de dominio Neo4j', [(50,180,205,110,'Estudiante',['usuario_id'],B),(390,80,205,110,'Curso',['curso_id'],M),(740,180,205,110,'Tema',['tema_id, slug'],G),(390,440,205,110,'Profesor',['usuario_id'],B),(50,440,205,110,'Estudiante',['usuario_id'],B)], [(255,210,390,140,'INSCRITO_EN'),(595,140,740,210,'TRATA_SOBRE'),(595,470,740,260,'DOMINA_TEMA'),(740,290,595,440,'PRERREQUISITO_DE'),(255,470,255,290,'COLABORO_CON'),(255,240,390,440,'INTERESADO_EN')]),
    'arquitectura_general.svg': ('Arquitectura general y limites de ejecucion', [(50,210,210,120,'Frontend web',['HTML / CSS / JS'],M),(340,190,240,160,'FastAPI en host',['REST + JWT','servicios y repositorios','worker Outbox'],B),(730,70,210,120,'PostgreSQL',['puerto 5433','volumen persistente'],G),(730,230,210,120,'MongoDB',['puerto 27018','volumen persistente'],M),(730,390,210,120,'Neo4j',['7475 y 7688','volumen persistente'],B),(340,450,240,100,'uploads en host',['archivos locales'],G)], [(260,270,340,270,'HTTP'),(580,230,730,130,'psycopg'),(580,270,730,290,'pymongo'),(580,310,730,450,'neo4j driver'),(460,350,460,450,'archivos')]),
    'arquitectura_integracion.svg': ('Autoridad de datos y proyecciones', [(50,180,280,190,'PostgreSQL',['usuarios y matriculas','cursos y actividades','notas y Outbox'],M),(410,180,280,190,'MongoDB',['materiales y entregas','detalle de actividad','espejo de notas'],G),(770,180,280,190,'Neo4j',['intereses y prerrequisitos','red de colaboracion'],B),(410,470,280,100,'Worker / servicios',['eventos y reintentos'],M)], [(330,240,410,240,'UUID / evento'),(690,240,770,240,'proyeccion'),(550,470,190,370,'Outbox'),(550,470,910,370,'estado de entrega')]),
    'despliegue.svg': ('Despliegue local declarado en Docker Compose', [(50,140,270,120,'Host Windows',['Frontend + FastAPI','127.0.0.1:8000'],M),(420,90,260,130,'Contenedor PostgreSQL',['16.16; host 5433'],G),(770,90,260,130,'Contenedor MongoDB',['8.0.38; host 27018'],M),(420,370,260,130,'Contenedor Neo4j',['5.26.32; 7475 / 7688'],B),(770,370,260,130,'Directorios host',['uploads y logs'],G)], [(320,190,420,150,'loopback'),(320,210,770,150,'loopback'),(320,240,420,430,'loopback'),(320,270,770,430,'archivos')]),
    'secuencia_entrega.svg': ('Secuencia de entrega grupal (flujo verificado)', [(30,150,180,110,'Frontend',['selecciona autores'],M),(260,150,190,110,'FastAPI',['JWT, rol, formato'],B),(520,80,200,110,'PostgreSQL',['actividad e inscripcion'],G),(520,270,200,110,'MongoDB',['inserta entrega'],M),(820,270,200,110,'Neo4j',['MERGE colaboracion'],B),(820,450,200,100,'MongoDB',['estado sincronizado'],G)], [(210,205,260,205,'POST'),(450,190,520,135,'valida'),(450,220,520,320,'si procede'),(720,320,820,320,'proyecta'),(920,380,920,450,'actualiza')]),
    'secuencia_outbox.svg': ('Recuperacion Outbox (fallo y reintento)', [(40,170,220,120,'API',['transaccion SQL'],M),(350,170,220,120,'PostgreSQL',['dato + evento atomico'],G),(670,80,220,120,'Worker',['claim SKIP LOCKED'],B),(670,330,220,120,'Neo4j',['no disponible'],G),(350,460,220,100,'Worker retry',['relee pendiente'],B)], [(260,220,350,220,'COMMIT'),(570,200,670,140,'claim'),(780,200,780,330,'error; queda pendiente'),(670,390,570,500,'espera/reintenta'),(460,460,460,290,'procesado al recuperar')]),
}

for name, spec in SPECS.items():
    (OUT / name).write_text(diagram(*spec), encoding='utf-8')
