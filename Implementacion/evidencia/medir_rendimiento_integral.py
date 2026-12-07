"""Measure the integrated SQL -> MongoDB -> Neo4j group-submission write."""
from __future__ import annotations
import json, math, statistics, time
from pathlib import Path
from bson import ObjectId
from neo4j import GraphDatabase
from pymongo import MongoClient
from app.core.config import get_settings
from validar_fase4 import api, login
from validar_incremento2 import multipart

ROOT=Path(__file__).resolve().parents[2]
BASE='http://127.0.0.1:8000'

def credentials(prefix):
    lines=(ROOT/'Implementacion/evidencia/demo_access.local.txt').read_text(encoding='utf-8').splitlines()
    line=next(x for x in lines if x.startswith(prefix))
    return tuple(line[len(prefix):].split(' | '))

def percentile95(values):
    ordered=sorted(values)
    return ordered[math.ceil(.95*len(ordered))-1]

def main():
    settings=get_settings()
    ready=api('GET','/health/ready')[1]
    if ready.get('status')!='ready': raise RuntimeError('La API no tiene listos los tres motores.')
    email_a,password_a=credentials('Estudiante 1: ')
    email_b,password_b=credentials('Estudiante 2: ')
    professor_line=next(x for x in (ROOT/'Implementacion/evidencia/demo_access.local.txt').read_text(encoding='utf-8').splitlines() if x.startswith('Profesores: '))[len('Profesores: '):].split('; ')[0]
    prof_email,prof_password=professor_line.split(' | ',1)
    token_a=login(email_a,password_a); token_prof=login(prof_email,prof_password)
    with connect_db(settings) as db:
        ids={r[0]:str(r[1]) for r in db.execute('SELECT correo,usuario_id FROM miraiacademy.usuario WHERE correo = ANY(%s)',([email_a,email_b],)).fetchall()}
        course_id=str(db.execute("SELECT c.curso_id FROM miraiacademy.curso c JOIN miraiacademy.inscripcion i ON i.curso_id=c.curso_id WHERE i.estudiante_id=%s AND c.estado='publicado' ORDER BY c.nombre LIMIT 1",(ids[email_a],)).fetchone()[0])
        activity=db.execute("SELECT actividad_id FROM miraiacademy.actividad WHERE curso_id=%s AND estado='publicada' AND (fecha_limite IS NULL OR fecha_limite>now()) ORDER BY creado_en LIMIT 1",(course_id,)).fetchone()
    if not activity: raise RuntimeError('No hay actividad publicada y vigente para medir.')
    activity_id=str(activity[0]); elapsed=[]; delivery_ids=[]
    for i in range(20):
        started=time.perf_counter()
        code,result=multipart(f'/actividades/{activity_id}/entregas',{'coautores':json.dumps([ids[email_a],ids[email_b]]),'contenido':f'Medicion controlada de entrega grupal {i+1:02d}.'},token_a)
        elapsed.append((time.perf_counter()-started)*1000)
        if code!=201: raise RuntimeError(f'Entrega integrada {i+1}: HTTP {code}; {result}')
        delivery_ids.append(result['entrega_id'])
        print(f'CHECK PASS integrated delivery {i+1:02d}/20',flush=True)
    with MongoClient(settings.mongo_uri.get_secret_value()) as client:
        collection=client[settings.mongo_database].entregas
        query={'_id':{'$in':[ObjectId(x) for x in delivery_ids]}}
        found=collection.count_documents(query)
        synced=collection.count_documents({**query,'estado_grafo.estado':'sincronizado'})
    if found!=20 or synced!=20: raise RuntimeError(f'MongoDB: {found}/20 entregas, {synced}/20 sincronizadas.')
    with GraphDatabase.driver(settings.neo4j_uri,auth=(settings.neo4j_username,settings.neo4j_password.get_secret_value())) as driver:
        with driver.session() as session:
            row=session.run("MATCH (:Estudiante {usuario_id:$a})-[r:COLABORO_CON]-(:Estudiante {usuario_id:$b}) RETURN size(r.entrega_ids) AS n",a=ids[email_a],b=ids[email_b]).single()
            if not row or row['n']<20: raise RuntimeError('Neo4j no conserva la evidencia de las 20 entregas.')
    metrics={'count':20,'mean_ms':round(statistics.mean(elapsed),2),'p50_ms':round(statistics.median(elapsed),2),'p95_ms':round(percentile95(elapsed),2),'max_ms':round(max(elapsed),2)}
    result={'route':f'POST /actividades/{activity_id}/entregas','status':201,'integrated_models':['PostgreSQL authorization','MongoDB delivery','Neo4j COLABORO_CON'],'metrics':metrics}
    print('CHECK PASS all 20 deliveries verified in MongoDB and Neo4j collaboration evidence.',flush=True)
    print('INTEGRATED_LATENCY_JSON='+json.dumps(result,ensure_ascii=False))


def connect_db(settings):
    from psycopg import connect
    return connect(settings.postgres_dsn.get_secret_value())

if __name__=='__main__': main()
