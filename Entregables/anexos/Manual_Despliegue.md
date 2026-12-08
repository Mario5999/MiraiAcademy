# Manual de despliegue reproducible (entorno local)

Requisitos declarados en `Implementacion/README.md`: Windows 10/11, PowerShell, Docker Desktop, Python 3.12+. Node.js 24 para evidencia browser opcional. Puertos loopback: PostgreSQL 5433, MongoDB 27018, Neo4j Browser 7475 y Bolt 7688, API 8000.

```powershell
git clone https://github.com/Mario5999/INGENIERIA-DE-DATOS.git
cd INGENIERIA-DE-DATOS
Copy-Item Implementacion/.env.example Implementacion/.env
# Completar valores locales seguros del .env sin incluirlos en el informe
docker compose --env-file Implementacion/.env up -d --wait --wait-timeout 240
python -m venv backend/.venv
backend/.venv/Scripts/python.exe -m pip install -e ./backend
backend/.venv/Scripts/python.exe backend/run.py
```

API y archivos se ejecutan en el host; las tres bases corren en Compose con volúmenes persistentes. Scripts SQL/Mongo se montan como inicializadores para volúmenes nuevos; Neo4j constraints se montan como archivo de consulta y se aplican por herramienta del proyecto. Ejecutar la carga demo solo una vez por ambiente:

```powershell
backend/.venv/Scripts/python.exe Implementacion/evidencia/seed_demo.py
```

Accesos: UI `http://127.0.0.1:8000/`; Swagger `http://127.0.0.1:8000/docs`; readiness `/health/ready`; liveness `/health/live`. Verificación PowerShell: `Invoke-RestMethod http://127.0.0.1:8000/health/ready`. No copiar `.env` ni `demo_access.local.txt` al informe. Para detener conservando datos: `docker compose --env-file Implementacion/.env down`.

Los scripts de validación escriben datos, archivos o reinician Neo4j. Para repetirlos se recomienda entorno desechable y respaldado; no se ejecutaron al preparar este documento. El arranque limpio histórico usí proyecto Compose aislado y volúmenes independientes. No usar `down -v` sobre datos que deban conservarse. Problemas frecuentes: confirmar Docker Desktop activo; revisar readiness; verificar que puertos 5433/27018/7475/7688/8000 están libres; en Windows usar `backend/run.py` (SelectorEventLoop); revisar variables requeridas desde `.env.example` sin publicar valores.
