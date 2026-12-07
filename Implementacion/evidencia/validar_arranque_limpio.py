"""Rebuild an isolated Compose project from empty volumes and probe its API readiness."""
from __future__ import annotations
import os, re, shutil, subprocess, sys, tempfile, time, uuid
from pathlib import Path
from urllib.error import URLError
from urllib.request import urlopen
from urllib.parse import urlsplit, urlunsplit
from psycopg import connect
from psycopg.conninfo import conninfo_to_dict, make_conninfo
from pymongo import MongoClient
from neo4j import GraphDatabase
from app.core.config import get_settings

ROOT=Path(__file__).resolve().parents[2]
EVIDENCE=ROOT/'Implementacion/evidencia/arranque_limpio.txt'
PORTS={'postgres':15433,'mongo':12718,'neo4j_http':17475,'neo4j_bolt':17688,'api':18001}

def run(args,timeout=240,check=True):
    p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=timeout)
    if check and p.returncode: raise RuntimeError(f"Command failed ({args[0]}), exit {p.returncode}: {p.stderr[-1200:]}")
    return p

def main():
    project='miraiacademy-clean-'+uuid.uuid4().hex[:8]
    compose_path=ROOT/f'.docker-compose-{project}.yml'
    upload_path=(ROOT/'uploads'/('cleanroom-'+project)).resolve()
    api_proc=None; report=[]; composed=False; api_log_handle=None; ready=False
    try:
        text=(ROOT/'docker-compose.yml').read_text(encoding='utf-8')
        text=text.replace('name: miraiacademy-phase3',f'name: {project}')
        for service in ('postgres','mongo','neo4j'):
            text=text.replace(f'container_name: miraiacademy-phase3-{service}',f'container_name: {project}-{service}')
        text=text.replace('127.0.0.1:5433:5432',f"127.0.0.1:{PORTS['postgres']}:5432")
        text=text.replace('127.0.0.1:27018:27017',f"127.0.0.1:{PORTS['mongo']}:27017")
        text=text.replace('127.0.0.1:7475:7474',f"127.0.0.1:{PORTS['neo4j_http']}:7474")
        text=text.replace('127.0.0.1:7688:7687',f"127.0.0.1:{PORTS['neo4j_bolt']}:7687")
        compose_path.write_text(text,encoding='utf-8')
        base=['docker','compose','--project-name',project,'--env-file','Implementacion/.env','-f',compose_path.name]
        composed=True
        run(base+['up','-d','--wait','--wait-timeout','300'],timeout=360)
        report.append('PASS isolated PostgreSQL, MongoDB and Neo4j started with new project-scoped volumes.')
        settings=get_settings()
        pg=conninfo_to_dict(settings.postgres_dsn.get_secret_value()); pg.update(host='127.0.0.1',port=str(PORTS['postgres']))
        with connect(make_conninfo(**pg)) as db:
            tables=db.execute("SELECT count(*) FROM information_schema.tables WHERE table_schema='miraiacademy' AND table_type='BASE TABLE'").fetchone()[0]
            roles=db.execute('SELECT count(*) FROM miraiacademy.rol').fetchone()[0]
            domain_rows=sum(db.execute(f'SELECT count(*) FROM miraiacademy.{t}').fetchone()[0] for t in ['usuario','tema','curso','inscripcion','actividad','calificacion','outbox_evento'])
        if tables!=12 or roles!=3 or domain_rows!=0: raise RuntimeError(f'Fresh SQL check unexpected: tables={tables}, roles={roles}, domain_rows={domain_rows}.')
        report.append('PASS PostgreSQL initialized 12 tables and 3 roles; domain tables are empty.')
        uri=settings.mongo_uri.get_secret_value(); parts=urlsplit(uri); mongo_uri=urlunsplit((parts.scheme,parts.netloc.rsplit('@',1)[0]+'@127.0.0.1:'+str(PORTS['mongo']),parts.path,parts.query,parts.fragment)) if '@' in parts.netloc else urlunsplit((parts.scheme,'127.0.0.1:'+str(PORTS['mongo']),parts.path,parts.query,parts.fragment))
        with MongoClient(mongo_uri,serverSelectionTimeoutMS=10000) as client:
            db=client[settings.mongo_database]; names=set(db.list_collection_names())
            if not {'materiales','actividades','entregas'} <= names: raise RuntimeError(f'Mongo collections missing: {sorted(names)}')
            if any(db[n].count_documents({}) for n in ('materiales','actividades','entregas')): raise RuntimeError('Mongo collections should be empty on clean boot.')
        report.append('PASS MongoDB initialized three validated collections with no documents.')
        bolt=f'bolt://127.0.0.1:{PORTS["neo4j_bolt"]}'
        with GraphDatabase.driver(bolt,auth=(settings.neo4j_username,settings.neo4j_password.get_secret_value())) as driver:
            driver.verify_connectivity()
            cypher=(ROOT/'Implementacion/neo4j/001_constraints.cypher').read_text(encoding='utf-8-sig')
            cypher='\n'.join(line.split('//',1)[0] for line in cypher.splitlines())
            with driver.session() as session:
                for statement in cypher.split(';'):
                    if statement.strip(): session.run(statement).consume()
                constraints=session.run('SHOW CONSTRAINTS').data()
                nodes=session.run('MATCH (n) RETURN count(n) AS n').single()['n']
            if len(constraints)<5 or nodes!=0: raise RuntimeError(f'Fresh Neo4j check unexpected: constraints={len(constraints)}, nodes={nodes}.')
        report.append('PASS Neo4j accepted five identity constraints and starts without nodes.')
        env=os.environ.copy(); env.update({
            'MIRAI_API_POSTGRES_DSN':make_conninfo(**pg),
            'MIRAI_API_MONGO_URI':mongo_uri,
            'MIRAI_NEO4J_URI':bolt,
            'MIRAI_NEO4J_PASSWORD':settings.neo4j_password.get_secret_value(),
            'MIRAI_NEO4J_USERNAME':settings.neo4j_username,
            'JWT_SECRET_KEY':settings.jwt_secret_key.get_secret_value(),
            'MIRAI_MONGO_DATABASE':settings.mongo_database,
            'MIRAI_UPLOAD_ROOT':str(upload_path),
        })
        upload_path.mkdir(parents=True,exist_ok=True)
        api_log_path=ROOT/'Implementacion/evidencia/arranque_limpio_api.log'
        api_log_handle=api_log_path.open('w',encoding='utf-8')
        if sys.platform=='win32':
            startup="import asyncio,uvicorn; asyncio.run(uvicorn.Server(uvicorn.Config('app.main:app',host='127.0.0.1',port="+str(PORTS['api'])+",reload=False)).serve(),loop_factory=asyncio.SelectorEventLoop)"
            command=[sys.executable,'-c',startup]
        else:
            command=[sys.executable,'-m','uvicorn','app.main:app','--host','127.0.0.1','--port',str(PORTS['api'])]
        api_proc=subprocess.Popen(command,cwd=ROOT/'backend',env=env,stdout=api_log_handle,stderr=subprocess.STDOUT,creationflags=getattr(subprocess,'CREATE_NO_WINDOW',0))
        ready=False; last_body='sin respuesta HTTP'
        for _ in range(40):
            if api_proc.poll() is not None: raise RuntimeError('API process exited before readiness.')
            try:
                with urlopen(f"http://127.0.0.1:{PORTS['api']}/health/ready",timeout=2) as response:
                    body=response.read().decode('utf-8')
                    last_body=f'HTTP {response.status}: {body}'
                    if response.status==200 and all(k in body for k in ('postgresql','mongodb','neo4j')): ready=True; break
            except (URLError,TimeoutError): pass
            time.sleep(1)
        if not ready:
            api_log_handle.flush()
            tail=api_log_path.read_text(encoding='utf-8',errors='replace').splitlines()[-30:]
            raise RuntimeError(f'Isolated API did not report all dependencies ready after 40 probes; last response: {last_body}; process_exit={api_proc.poll()}; startup log: {" | ".join(tail)}.')
        report.append('PASS isolated API started on alternate port and reports all three databases ready.')
        api_log_handle.flush()
        print('\n'.join('CHECK '+x for x in report),flush=True)
    finally:
        if api_proc is not None:
            api_proc.terminate()
            try: api_proc.wait(timeout=10)
            except subprocess.TimeoutExpired: api_proc.kill(); api_proc.wait(timeout=5)
        if api_log_handle is not None: api_log_handle.close()
        if composed:
            run(['docker','compose','--project-name',project,'--env-file','Implementacion/.env','-f',compose_path.name,'down','-v','--remove-orphans'],timeout=180,check=False)
        compose_path.unlink(missing_ok=True)
        if upload_path.exists() and upload_path.is_relative_to((ROOT/'uploads').resolve()): shutil.rmtree(upload_path)
        if report: EVIDENCE.write_text('\n'.join(report)+'\n',encoding='utf-8')

if __name__=='__main__': main()

