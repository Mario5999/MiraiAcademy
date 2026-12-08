# Fuente del informe final Mirai Academy V5

Esta carpeta contiene la fuente editable de V5, sus figuras y capturas, los diagramas TikZ y sus exportaciones SVG. El PDF de salida está en `../Informe_Final_MiraiAcademy_v5.pdf`. Los informes V2, V3 y V4 permanecen como versiones anteriores.

## Compilación

Requiere XeLaTeX, Biber, Latin Modern Roman y los paquetes usados en `preambulo.tex`. Desde PowerShell, situado en esta carpeta, ejecuta `./compilar_v5.ps1`. El script genera el PDF V5 en `../Informe_Final_MiraiAcademy_v5.pdf`.

La suite de 53 casos y las métricas de latencia son resultados históricos documentados; V5 no vuelve a ejecutar pruebas de la aplicación ni modifica datos o volúmenes. La revisión del documento está en `Validacion_Final.md`; los datos que requieren confirmación humana están en `Pendientes_Confirmacion.md`.
