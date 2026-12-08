from __future__ import annotations

import base64
import mimetypes
import subprocess
import tempfile
from pathlib import Path

from PyPDF2 import PdfMerger, PdfReader


ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent
SOURCE_HTML = OUT / "informe_final_miraiacademy.html"
COVER_PDF = OUT / "__cover_not_used.pdf"
FINAL_PDF = OUT / "Informe_Final_MiraiAcademy_v2.pdf"
CDP_PRINTER = OUT / "print_html_cdp.mjs"


def inline_project_images(html: str) -> str:
    paths = {
        "../Implementacion/evidencia/fase5_capturas/estudiante-recomendaciones-390.png": ROOT
        / "Implementacion/evidencia/fase5_capturas/estudiante-recomendaciones-390.png",
        "../Implementacion/evidencia/fase5_capturas/administrador-temas-390.png": ROOT
        / "Implementacion/evidencia/fase5_capturas/administrador-temas-390.png",
        "../Implementacion/evidencia/fase5_capturas/profesor-red-detalle-1440.png": ROOT
        / "Implementacion/evidencia/fase5_capturas/profesor-red-detalle-1440.png",
    }
    for svg_path in (OUT / "diagramas").glob("*.svg"):
        if svg_path.name == "logo_upchiapas.png":
            continue
        paths[f"diagramas/{svg_path.name}"] = svg_path
    for source, image_path in paths.items():
        if not image_path.is_file():
            raise FileNotFoundError(f"Falta una captura incluida en el informe: {image_path}")
        mime = mimetypes.guess_type(image_path.name)[0] or "application/octet-stream"
        encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
        html = html.replace(source, f"data:{mime};base64,{encoded}")
    return html


def print_html_to_pdf(html: str, html_path: Path, pdf_path: Path) -> None:
    html_path.write_text(html, encoding="utf-8")
    result = subprocess.run(
        ["node", str(CDP_PRINTER), str(html_path.resolve()), str(pdf_path)],
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )
    if result.returncode != 0 or not pdf_path.is_file() or pdf_path.stat().st_size < 10_000:
        raise RuntimeError(
            f"Edge no pudo renderizar {html_path.name}. "
            f"Código={result.returncode}; stderr={result.stderr[-1200:]}"
        )


def reconstructed_cover_html() -> str:
    logo_path = OUT / "diagramas" / "logo_upchiapas.png"
    logo = base64.b64encode(logo_path.read_bytes()).decode("ascii") if logo_path.is_file() else ""
    return """<!doctype html><html lang='es'><head><meta charset='utf-8'><style>
@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;font-family:'Segoe UI',Arial,sans-serif;color:#173c37}.page{width:210mm;height:297mm;padding:18mm 22mm;position:relative;overflow:hidden;background:#f8fbf9}.band{height:12mm;background:#16866f;margin:-18mm -22mm 14mm}.logo{width:105mm;height:25mm;object-fit:contain;display:block;margin:0 auto 8mm}.univ{text-align:center;font-size:12pt;font-weight:700;color:#145b4a;margin:0 0 4mm}.degree{text-align:center;font-size:10pt;color:#526764}.tag{text-align:center;color:#a47a35;letter-spacing:1.3pt;text-transform:uppercase;font-size:9pt;margin-top:12mm}h1{text-align:center;font-size:31pt;color:#16866f;margin:4mm 0}.subtitle{text-align:center;font-size:13pt;line-height:1.4;color:#526764;margin:0 auto 9mm;max-width:160mm}.student{text-align:center;font-size:15pt;font-weight:650;margin:0 0 2mm}.id{text-align:center;color:#16866f;margin-bottom:8mm}.info{width:156mm;margin:auto;border-collapse:collapse;font-size:9.5pt}.info td{padding:2.2mm;border-bottom:1px solid #dce9e3}.info td:first-child{width:42mm;color:#627671;font-weight:600}.footer{position:absolute;bottom:15mm;left:22mm;right:22mm;text-align:center;color:#647975;font-size:8.3pt}.rule{position:absolute;left:22mm;right:22mm;bottom:24mm;height:2px;background:#16866f}a{color:#145b4a}
</style></head><body><main class='page'><div class='band'></div><img class='logo' src='data:image/png;base64,LOGO' alt='Logotipo UP Chiapas'><p class='univ'>UNIVERSIDAD POLIT&Eacute;CNICA DE CHIAPAS</p><p class='degree'>Ingenier&iacute;a en Tecnolog&iacute;as de la Informaci&oacute;n e Innovaci&oacute;n Digital</p><p class='tag'>Proyecto integrador &middot; Bases de datos</p><h1>MIRAI ACADEMY</h1><p class='subtitle'>Dise&ntilde;o e integraci&oacute;n de PostgreSQL, MongoDB y Neo4j en una plataforma acad&eacute;mica colaborativa</p><p class='student'>Mario Alberto Velazquez Tovilla</p><p class='id'>Matr&iacute;cula 243716</p><table class='info'><tr><td>Materia</td><td>Base de datos en la nube</td></tr><tr><td>Grado y grupo</td><td>7.&ordm; B</td></tr><tr><td>Proyecto</td><td>Proyecto integrador</td></tr><tr><td>Profesor</td><td>Pendiente de confirmar</td></tr><tr><td>Evaluaci&oacute;n</td><td>Pendiente de confirmar</td></tr><tr><td>Periodo</td><td>Pendiente de confirmar</td></tr><tr><td>Fecha y lugar</td><td>7 de diciembre de 2026 ? Suchiapa, Chiapas</td></tr><tr><td>Repositorio</td><td>github.com/Mario5999/INGENIERIA-DE-DATOS</td></tr><tr><td>Evidencias</td><td>Implementacion/evidencia/ (local; URL p&uacute;blica no localizada)</td></tr></table><div class='rule'></div><p class='footer'>INFORME FINAL &middot; MIRAI ACADEMY</p></main></body></html>""".replace("LOGO", logo)


def main() -> None:
    if not SOURCE_HTML.is_file():
        raise FileNotFoundError("No se encontró el HTML del informe.")
    if not CDP_PRINTER.is_file():
        raise FileNotFoundError(f"No se encontró el renderer CDP {CDP_PRINTER}")

    html = inline_project_images(SOURCE_HTML.read_text(encoding="utf-8"))
    with tempfile.TemporaryDirectory(prefix="miraiacademy-pdf-") as temp:
        temp_path = Path(temp)
        render_html = temp_path / "informe.html"
        body_pdf = temp_path / "informe_sin_portada.pdf"
        cover_pdf = COVER_PDF if COVER_PDF.is_file() else temp_path / "portada_equivalente.pdf"
        print_html_to_pdf(html, render_html, body_pdf)
        if not COVER_PDF.is_file():
            print_html_to_pdf(
                reconstructed_cover_html(),
                temp_path / "portada.html",
                cover_pdf,
            )

        cover_reader = PdfReader(str(cover_pdf))
        body_reader = PdfReader(str(body_pdf))
        if len(cover_reader.pages) != 1 or len(body_reader.pages) < 10:
            raise RuntimeError(
                f"Conteo de páginas inesperado: portada={len(cover_reader.pages)}, "
                f"cuerpo={len(body_reader.pages)}"
            )

        merger = PdfMerger()
        merger.append(str(cover_pdf))
        merger.append(str(body_pdf))
        merger.add_metadata(
            {
                "/Title": "Mirai Academy — Proyecto final de bases de datos",
                "/Author": "Mario Alberto Velazquez Tovilla",
                "/Subject": "Diseño, desarrollo e integración de PostgreSQL, MongoDB y Neo4j",
                "/Keywords": "Mirai Academy, bases de datos, FastAPI, PostgreSQL, MongoDB, Neo4j",
            }
        )
        with FINAL_PDF.open("wb") as output:
            merger.write(output)
        merger.close()

    final_reader = PdfReader(str(FINAL_PDF))
    if len(final_reader.pages) != 1 + len(body_reader.pages):
        raise RuntimeError("La unión de portada y cuerpo no conservó todas las páginas.")
    print(f"PDF generado: {FINAL_PDF}")
    print(f"Portada: {'PDF proporcionado' if COVER_PDF.is_file() else 'equivalente reconstruida con los datos recuperados'}")
    print(f"Páginas: {len(final_reader.pages)} (portada incluida)")
    print(f"Tamaño: {FINAL_PDF.stat().st_size:,} bytes")


if __name__ == "__main__":
    main()
