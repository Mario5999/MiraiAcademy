"""Create a clean, realistic local Mirai Academy dataset. Run after limpiar_datos_locales.py --apply."""
from __future__ import annotations
import json, secrets
from pathlib import Path
from uuid import uuid4
from psycopg import connect
from pwdlib import PasswordHash
from app.core.config import get_settings
from validar_fase4 import api, login
from validar_incremento2 import assert_status, multipart

ROOT=Path(__file__).resolve().parents[2]

def create_account(settings, role, email, first, last):
    user_id=uuid4(); password=secrets.token_urlsafe(24)
    password_hash=PasswordHash.recommended().hash(password)
    with connect(settings.postgres_dsn.get_secret_value()) as db:
        role_id=db.execute('SELECT rol_id FROM miraiacademy.rol WHERE nombre=%s',(role,)).fetchone()[0]
        db.execute('INSERT INTO miraiacademy.usuario (usuario_id,rol_id,correo,password_hash) VALUES (%s,%s,%s,%s)',(user_id,role_id,email,password_hash))
        if role=='Profesor': db.execute('INSERT INTO miraiacademy.profesor (usuario_id,nombre,apellido) VALUES (%s,%s,%s)',(user_id,first,last))
        if role=='Estudiante': db.execute('INSERT INTO miraiacademy.estudiante (usuario_id,nombre,apellido) VALUES (%s,%s,%s)',(user_id,first,last))
    return str(user_id),password

def check(code, payload, expected, label):
    assert_status(code,expected,payload,label)
    return payload

def main():
    settings=get_settings()
    with connect(settings.postgres_dsn.get_secret_value()) as db:
        if db.execute('SELECT count(*) FROM miraiacademy.usuario').fetchone()[0]:
            raise RuntimeError('La base no está vacía. Limpia el dataset local antes de cargar la semilla.')
    admin_id,admin_password=create_account(settings,'Administrador','demo-admin@miraiacademy.example.com','Coordinación','Académica')
    prof1_id,prof1_password=create_account(settings,'Profesor','demo-profesor-elena@miraiacademy.example.com','Elena','Montes')
    prof2_id,prof2_password=create_account(settings,'Profesor','demo-profesor-raul@miraiacademy.example.com','Raúl','Mendoza')
    admin_token=login('demo-admin@miraiacademy.example.com',admin_password)
    prof1_token=login('demo-profesor-elena@miraiacademy.example.com',prof1_password)
    prof2_token=login('demo-profesor-raul@miraiacademy.example.com',prof2_password)

    topics={}
    for key,name,description in [
        ('python','Fundamentos de Python','Variables, funciones y estructuras para resolver problemas.'),
        ('graphs','Bases de datos de grafos','Modelado de nodos, relaciones y recorridos.'),
        ('ai','Inteligencia artificial aplicada','Usos responsables de IA en actividades de aprendizaje.'),
    ]:
        topics[key]=check(*api('POST','/temas',{'nombre':name,'descripcion':description},token=admin_token),201,f'crear tema {name}')
    for professor_id,ids in ((prof1_id,[topics['graphs']['tema_id']]),(prof2_id,[topics['ai']['tema_id']])):
        check(*api('PUT',f'/profesores/{professor_id}/temas',{'tema_ids':ids},token=admin_token),200,'asignar especialidad')
    check(*api('PUT',f"/temas/{topics['ai']['tema_id']}/prerrequisitos",{'prerrequisito_ids':[topics['python']['tema_id']]},token=admin_token),200,'definir prerrequisito')

    courses=[]
    for token,name,description,topic in [
        (prof1_token,'Laboratorio de Bases de Datos de Grafos','Diseño de un mapa de conocimiento académico y sus relaciones.',topics['graphs']),
        (prof2_token,'Introducción a la IA Educativa','Aplicaciones de inteligencia artificial en contextos de aprendizaje.',topics['ai']),
    ]:
        course=check(*api('POST','/cursos',{'nombre':name,'descripcion':description,'tema_ids':[topic['tema_id']]},token=token),201,'crear curso')
        check(*api('POST',f"/cursos/{course['curso_id']}/publicar",token=token),200,'publicar curso')
        courses.append(course)
    guide=ROOT/'Guia_Proyecto_Final_Bases_Datos.pdf'
    if not guide.is_file(): raise FileNotFoundError(guide)
    material=check(*multipart(f"/cursos/{courses[0]['curso_id']}/materiales",{'titulo':'Guía del proyecto integrador','descripcion':'Criterios de modelado, implementación y validación.'},prof1_token,[('archivo',guide.name,'application/pdf',guide.read_bytes())]),201,'subir guía PDF')
    check(*multipart(f"/cursos/{courses[1]['curso_id']}/materiales",{'titulo':'Documentación de PostgreSQL','descripcion':'Referencia oficial para el trabajo con SQL.','url':'https://www.postgresql.org/docs/'},prof2_token),201,'agregar referencia web')

    students=[]
    for email,first,last in [
        ('demo-estudiante-ana@miraiacademy.example.com','Ana','López'),('demo-estudiante-bruno@miraiacademy.example.com','Bruno','Méndez'),
        ('demo-estudiante-camila@miraiacademy.example.com','Camila','Ruiz'),('demo-estudiante-diego@miraiacademy.example.com','Diego','Hernández')]:
        password=secrets.token_urlsafe(24)
        student=check(*api('POST','/auth/registro',{'correo':email,'password':password,'nombre':first,'apellido':last}),201,'registrar estudiante')
        token=login(email,password)
        check(*api('POST',f"/cursos/{courses[0]['curso_id']}/inscribir",token=token),200,'inscribir estudiante')
        students.append({'email':email,'password':password,'id':student['usuario_id'],'token':token})
    check(*api('PUT','/estudiantes/me/intereses',{'tema_ids':[topics['python']['tema_id'],topics['ai']['tema_id']]},token=students[0]['token']),200,'asignar intereses de Ana')
    check(*api('PUT','/estudiantes/me/intereses',{'tema_ids':[topics['graphs']['tema_id']]},token=students[1]['token']),200,'asignar intereses de Bruno')

    activity=check(*api('POST',f"/cursos/{courses[0]['curso_id']}/actividades",{
        'titulo':'Proyecto: mapa de conocimiento académico','ponderacion':'30.00',
        'instrucciones':'Construyan en equipo un mapa de conceptos y relaciones de un tema de estudio.',
        'rubrica':[{'criterio':'Claridad del modelo','maximo':10},{'criterio':'Justificación de relaciones','maximo':10}],
    },token=prof1_token),201,'crear actividad grupal')
    check(*api('POST',f"/actividades/{activity['actividad_id']}/publicar",token=prof1_token),200,'publicar actividad')
    authors=[students[0]['id'],students[1]['id']]
    delivery=check(*multipart(f"/actividades/{activity['actividad_id']}/entregas",{
        'coautores':json.dumps(authors),'contenido':'Mapa inicial: estudiantes, temas y cursos relacionados mediante intereses y colaboraciones.'
    },students[0]['token']),201,'crear entrega grupal')
    check(*api('POST',f"/entregas/{delivery['entrega_id']}/calificar",{'nota':'9.25','observaciones':'Relaciones claras y bien justificadas.'},token=prof1_token),200,'calificar equipo')
    check(*api('PATCH',f"/entregas/{delivery['entrega_id']}/calificaciones/{students[1]['id']}",{'nota':'8.75','observaciones':'Ampliar la explicación del segundo recorrido.'},token=prof1_token),200,'ajustar nota individual')

    credentials=[
        'Mirai Academy | Cuentas locales de demostración',
        'Datos ficticios para uso local. No reutilizar ni publicar contraseñas.',
        f'Administrador: demo-admin@miraiacademy.example.com | {admin_password}',
        f'Profesores: demo-profesor-elena@miraiacademy.example.com | {prof1_password}; demo-profesor-raul@miraiacademy.example.com | {prof2_password}',
        *[f'Estudiante {i+1}: {s["email"]} | {s["password"]}' for i,s in enumerate(students)],
        f"Curso de grafos: {courses[0]['curso_id']}",f"Actividad grupal: {activity['actividad_id']}",f"Entrega de Ana y Bruno: {delivery['entrega_id']}",
        f"Guía cargada: {material['_id']}",
    ]
    (ROOT/'Implementacion/evidencia/demo_access.local.txt').write_text('\n'.join(credentials)+'\n',encoding='utf-8')
    print(json.dumps({'status':'ok','topics':3,'courses':2,'students':4,'group_delivery':delivery['entrega_id'],'grade':'9.25; Bruno adjusted to 8.75','downloadable_material':guide.name,'credentials_file':'Implementacion/evidencia/demo_access.local.txt'},ensure_ascii=False,indent=2))

if __name__=='__main__': main()
