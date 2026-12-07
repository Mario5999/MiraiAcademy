"""Remove the local validation/demo dataset while preserving the three role rows."""
from __future__ import annotations
import argparse, shutil
from pathlib import Path
from app.core.config import get_settings
from psycopg import connect
from pymongo import MongoClient
from neo4j import GraphDatabase

ROOT=Path(__file__).resolve().parents[2]
TABLES=('usuario','estudiante','profesor','tema','curso','profesor_curso','curso_tema','inscripcion','actividad','calificacion','outbox_evento')

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply',action='store_true',help='Delete all local project/demo records and uploaded test files.')
    args=parser.parse_args(); settings=get_settings()
    with connect(settings.postgres_dsn.get_secret_value()) as db:
        counts={t:db.execute(f'SELECT count(*) FROM miraiacademy.{t}').fetchone()[0] for t in TABLES}
        roles=db.execute('SELECT count(*) FROM miraiacademy.rol').fetchone()[0]
        prefixes=db.execute("SELECT count(*) FROM miraiacademy.usuario WHERE correo ILIKE 'smoke-%' OR correo ILIKE 'borde-%' OR correo ILIKE 'demo-profesor-%' OR correo ILIKE 'demo-%' OR correo ILIKE '%@mirai.academy.test'").fetchone()[0]
        total=counts['usuario']
        if total!=prefixes: raise RuntimeError(f'Refusing reset: {total-prefixes} user rows do not match known local demo/test prefixes.')
    with MongoClient(settings.mongo_uri.get_secret_value()) as client:
        mongo_counts={n:client[settings.mongo_database][n].count_documents({}) for n in ('materiales','actividades','entregas')}
    with GraphDatabase.driver(settings.neo4j_uri,auth=(settings.neo4j_username,settings.neo4j_password.get_secret_value())) as driver:
        with driver.session() as session:
            graph_nodes=session.run('MATCH (n) RETURN count(n) AS n').single()['n']
    print({'mode':'apply' if args.apply else 'dry-run','sql':counts,'roles_preserved':roles,'known_test_users':prefixes,'mongo':mongo_counts,'neo4j_nodes':graph_nodes})
    if not args.apply:
        print('Dry run only. Re-run with --apply to clean the local validation dataset.')
        return
    with connect(settings.postgres_dsn.get_secret_value()) as db:
        db.execute('TRUNCATE '+', '.join('miraiacademy.'+t for t in TABLES)+' RESTART IDENTITY CASCADE')
    with MongoClient(settings.mongo_uri.get_secret_value()) as client:
        for name in ('materiales','actividades','entregas'):
            client[settings.mongo_database][name].delete_many({})
    with GraphDatabase.driver(settings.neo4j_uri,auth=(settings.neo4j_username,settings.neo4j_password.get_secret_value())) as driver:
        with driver.session() as session: session.run('MATCH (n) DETACH DELETE n').consume()
    upload_root=settings.upload_root.resolve()
    if upload_root.exists():
        for item in upload_root.iterdir():
            if item.is_dir(): shutil.rmtree(item)
            else: item.unlink()
    (ROOT/'Implementacion/evidencia/demo_access.local.txt').unlink(missing_ok=True)
    (ROOT/'Implementacion/evidencia/fase5_capturas/guia-mirai-demo.pdf').unlink(missing_ok=True)
    print('PASS local records removed; PostgreSQL roles, Mongo validators/indexes and Neo4j constraints were retained.')

if __name__=='__main__': main()
