"""Run functional, browser, integrated latency and clean-volume checks; emit JUnit XML."""
from __future__ import annotations
import json, subprocess, sys, time, xml.etree.ElementTree as ET
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen

ROOT=Path(__file__).resolve().parents[2]
EVIDENCE=ROOT/'Implementacion/evidencia'
PY=sys.executable

def main():
    if hasattr(sys.stdout,'reconfigure'): sys.stdout.reconfigure(errors='replace')
    cases=[]; detail=[]
    def add(name,passed,message=''):
        cases.append((name,passed,message))
        detail.append(('PASS ' if passed else 'FAIL ')+name+((': '+message) if message else ''))
    try:
        with urlopen('http://127.0.0.1:8000/health/ready',timeout=3) as r:
            body=json.loads(r.read())
            if r.status!=200 or body.get('status')!='ready': raise RuntimeError(f'readiness={body}')
        add('Fase 4/5/6 integration precondition: API and 3 databases ready',True)
    except Exception as exc:
        add('Fase 4/5/6 integration precondition: API and 3 databases ready',False,str(exc)); return finish(cases,detail)

    steps=[
        ('Fase 4: auth, projection and recovery', [PY,'Implementacion/evidencia/validar_fase4.py'],'PASS'),
        ('Fase 4 increment 2: resources, grading and graph', [PY,'Implementacion/evidencia/validar_incremento2.py'],'PASS'),
        ('Fase 4 border cases and compensation', [PY,'Implementacion/evidencia/validar_borde_fase4.py'],'PASS'),
        ('Fase 5 browser end-to-end', ['node','Implementacion/evidencia/validar_ui_browser.mjs'],'BROWSER'),
        ('Fase 6 integrated three-model write latency', [PY,'Implementacion/evidencia/medir_rendimiento_integral.py'],'MEASURE'),
        ('Clean-volume rebuild and isolated API readiness', [PY,'Implementacion/evidencia/validar_arranque_limpio.py'],'CLEAN'),
    ]
    for label,command,mode in steps:
        started=time.perf_counter()
        try:
            p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=600)
        except subprocess.TimeoutExpired as exc:
            add(label,False,'timeout after 600 s'); break
        lines=p.stdout.splitlines()
        if mode=='PASS': markers=[x for x in lines if x.startswith('PASS ')]
        elif mode=='BROWSER':
            try:
                begin=next(i for i,x in enumerate(lines) if x.startswith('Duración automatizada:'))+1
                end=next(i for i,x in enumerate(lines[begin:],begin) if x.startswith('Vistas:'))
                markers=lines[begin:end]
            except StopIteration: markers=[]
        elif mode=='MEASURE': markers=[x for x in lines if x.startswith('CHECK PASS integrated delivery ') or x.startswith('CHECK PASS all 20')]
        else: markers=[x for x in lines if x.startswith('CHECK PASS ')]
        if p.returncode==0 and markers:
            for index,marker in enumerate(markers,1): add(f'{label} / {marker}',True)
            if mode=='MEASURE':
                try:
                    payload=next(x.split('=',1)[1] for x in lines if x.startswith('INTEGRATED_LATENCY_JSON='))
                    (EVIDENCE/'latencia_entrega_integrada.json').write_text(json.dumps(json.loads(payload),ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
                except (StopIteration,ValueError) as exc: add(f'{label} metrics artifact',False,str(exc))
        else:
            output='\n'.join((lines+['--- stderr ---']+p.stderr.splitlines())[-24:])
            add(label,False,f'exit={p.returncode}; observed markers={len(markers)}; {output[-1500:]}')
            break
        detail.append(f'INFO {label}: {len(markers)} checks in {time.perf_counter()-started:.1f}s')
    finish(cases,detail)

def finish(cases,detail):
    passed=sum(ok for _,ok,_ in cases); failed=len(cases)-passed
    suite=ET.Element('testsuite',name='MiraiAcademy Fases 4-6',tests=str(len(cases)),failures=str(failed),errors='0',skipped='0',timestamp=datetime.now().astimezone().isoformat())
    for name,ok,message in cases:
        case=ET.SubElement(suite,'testcase',classname='MiraiAcademy',name=name)
        if not ok: ET.SubElement(case,'failure',message=message[:500]).text=message
    tree=ET.ElementTree(suite); ET.indent(tree,space='  ')
    tree.write(EVIDENCE/'validacion_integral.xml',encoding='utf-8',xml_declaration=True)
    summary=[f"Validación integral Mirai Academy — {datetime.now().astimezone().isoformat(timespec='seconds')}",f'Casos reportados: {len(cases)}; aprobados: {passed}; fallidos: {failed}.',*detail]
    (EVIDENCE/'validacion_integral.txt').write_text('\n'.join(summary)+'\n',encoding='utf-8')
    print('\n'.join(summary))
    if failed: raise SystemExit(1)

if __name__=='__main__': main()
