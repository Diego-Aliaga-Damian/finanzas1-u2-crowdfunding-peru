# Diego Sebastián Aliaga Damián
# 2024200481M
# Tema 96: Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones
# Fecha: 2026-11-15
"""Arma la carpeta de entrega de la Unidad II según el numeral 2.5 de la consigna (y, con --zip, el comprimido).

Carpeta general con los nombres y apellidos completos y tres subcarpetas:
    N1_Productos_...            artículo (LaTeX y Typst), Beamer, póster, 20 pósteres, 20 artículos en inglés,
                                sus traducciones al español y el enlace del dashboard
    N2_Desarrollo_...           templates: journal (LaTeX y Typst), póster, Beamer, 20 pósteres y el código del dashboard
    N3_Base_de_datos_y_codigo_...   /codigo, /datos_crudos, /datos_procesados, /salidas, diccionario, README.md,
                                requirements.txt, .env.example, log_ejecucion.txt, incidencias_fuente.md y enlace de GitHub
Solo copia archivos: no recompila nada ni modifica el proyecto. Se vuelve a ejecutar cada vez que se agregan
artículos o traducciones. Al final imprime la lista de verificación con lo que falta.

Uso (desde la raíz del proyecto):
    python herramientas/entrega/armar_entrega.py          # arma la carpeta en entregas/
    python herramientas/entrega/armar_entrega.py --zip    # además crea APELLIDOS_NOMBRES_UNIDAD-II.zip
El Word de enlaces (carpeta general) necesita python-docx; sin él, el script lo avisa y arma el resto.
"""
from __future__ import annotations

import shutil
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
ENTREGAS = RAIZ / "entregas"
NOMBRE = "Diego_Sebastian_Aliaga_Damian"
GENERAL = ENTREGAS / "DIEGO_SEBASTIAN_ALIAGA_DAMIAN"            # «NOMBRES Y APELLIDOS completos» (2.5)
ZIP = ENTREGAS / "ALIAGA_DAMIAN_DIEGO_SEBASTIAN_UNIDAD-II.zip"   # «APELLIDOS_NOMBRES_UNIDAD-II.zip» (2.3)
N1 = GENERAL / f"N1_Productos_{NOMBRE}"
N2 = GENERAL / f"N2_Desarrollo_{NOMBRE}"
N3 = GENERAL / f"N3_Base_de_datos_y_codigo_{NOMBRE}"
REPOSITORIO = "https://github.com/Diego-Aliaga-Damian/finanzas1-u2-crowdfunding-peru"
DASHBOARD = "https://fincrowd-peru-diego-aliaga.streamlit.app/"
PORTAL = "https://diego-aliaga-damian.github.io/finanzas1-u2-crowdfunding-peru/"
WORD = GENERAL / f"Enlaces_del_proyecto_{NOMBRE}.docx"
ARTICULOS = ENTREGAS / "Carpeta_1_articulos"
SOBRAS = shutil.ignore_patterns("__pycache__", "*.pyc", "*.aux", "*.log", "*.bbl", "*.bcf", "*.blg", "*.run.xml",
                                "*.out", "*.toc", "*.nav", "*.snm", "*.fls", "*.fdb_latexmk", "*.synctex.gz", "*.pdf")
faltan: list[str] = []


def copiar(origen: Path, destino: Path, ignorar=None) -> None:
    if not origen.exists():
        faltan.append(f"No existe {origen.relative_to(RAIZ).as_posix()}")
        return
    destino.parent.mkdir(parents=True, exist_ok=True)
    if origen.is_dir():
        shutil.copytree(origen, destino, ignore=ignorar)
    else:
        shutil.copy2(origen, destino)


def enlace(destino: Path, url: str, texto: str) -> None:
    """Acceso directo de Windows (.url) y un .txt legible en cualquier sistema."""
    destino.with_suffix(".url").write_text(f"[InternetShortcut]\nURL={url}\n", encoding="utf-8")
    destino.with_suffix(".txt").write_text(f"{texto}\n{url}\n", encoding="utf-8")


def productos() -> None:
    copiar(RAIZ / "articulo" / "articulo.pdf", N1 / "Aliaga_Damian_articulo_FPF_Peru.pdf")
    copiar(RAIZ / "articulo_typst" / "articulo.pdf", N1 / "Aliaga_Damian_articulo_FPF_Peru_typst.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer.pdf", N1 / "Aliaga_Damian_beamer.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer_impresion.pdf", N1 / "Aliaga_Damian_beamer_para_imprimir.pdf")
    copiar(RAIZ / "productos" / "poster_articulo" / "poster_articulo.pdf", N1 / "Aliaga_Damian_poster_articulo.pdf")
    copiar(RAIZ / "productos" / "posteres_articulos" / "pdf", N1 / "Posteres_20_articulos_espanol")
    copiar(ARTICULOS / "1_originales_ingles", N1 / "Articulos_20_ingles_Q1_Q2",
           shutil.ignore_patterns("*.md", "desktop.ini"))
    copiar(ARTICULOS / "2_traducciones_espanol", N1 / "Articulos_20_traducidos_espanol",
           shutil.ignore_patterns("*.md", "desktop.ini"))
    enlace(N1 / "Dashboard_FinCrowd_Peru", DASHBOARD,
           "Dashboard interactivo del artículo (FinCrowd Perú), publicado en Streamlit Community Cloud:")


def desarrollo() -> None:
    art = N2 / "1_journal_LaTeX"
    copiar(RAIZ / "articulo" / "articulo.tex", art / "articulo.tex")
    copiar(RAIZ / "articulo" / "referencias.bib", art / "referencias.bib")
    copiar(RAIZ / "articulo" / "secciones", art / "secciones", SOBRAS)
    copiar(RAIZ / "articulo" / "generado", art / "generado", SOBRAS)
    copiar(RAIZ / "productos" / "poster_articulo", N2 / "2_poster_articulo_LaTeX", SOBRAS)
    copiar(RAIZ / "productos" / "beamer", N2 / "3_beamer_LaTeX", SOBRAS)
    copiar(RAIZ / "productos" / "posteres_articulos", N2 / "4_posteres_20_articulos_LaTeX",
           shutil.ignore_patterns("pdf", "__pycache__", "*.aux", "*.log", "*.bbl", "*.bcf", "*.blg", "*.run.xml",
                                  "*.out", "*.fls", "*.fdb_latexmk", "*.synctex.gz", "*.pdf"))
    copiar(RAIZ / "articulo_typst", N2 / "5_journal_Typst", SOBRAS)
    copiar(RAIZ / "dashboard", N2 / "6_dashboard_Streamlit", shutil.ignore_patterns("descargas", "__pycache__", "*.pyc"))
    copiar(RAIZ / ".streamlit" / "config.toml", N2 / "6_dashboard_Streamlit" / ".streamlit" / "config.toml")
    (N2 / "LEEME_desarrollo.txt").write_text(
        "Fuentes (templates) de los productos. Se compilan dentro de la estructura del repositorio, porque leen las\n"
        "tablas, figuras y cifras de /salidas y de articulo/generado:\n"
        f"  {REPOSITORIO}\n\n"
        "1_journal_LaTeX        articulo.tex (pdflatex + biber); secciones/ y generado/\n"
        "2_poster_articulo_LaTeX  poster_articulo.tex\n"
        "3_beamer_LaTeX         beamer.tex (proyectar) y beamer_impresion.tex (una diapositiva por hoja)\n"
        "4_posteres_20_articulos_LaTeX  plantilla_poster.tex y un .tex por artículo (articulos/)\n"
        "5_journal_Typst        articulo.typ: versión Typst del mismo artículo (typst compile articulo.typ --root ..)\n"
        f"6_dashboard_Streamlit  app.py: dashboard interactivo (streamlit run dashboard/app.py), publicado en {DASHBOARD}\n",
        encoding="utf-8")


def codigo_y_datos() -> None:
    for carpeta in ("codigo", "datos_crudos", "datos_procesados", "salidas"):
        copiar(RAIZ / carpeta, N3 / carpeta, shutil.ignore_patterns("__pycache__", "*.pyc"))
    for archivo in ("diccionario_variables.md", "README.md", "requirements.txt", ".env.example", "log_ejecucion.txt",
                    "incidencias_fuente.md"):
        copiar(RAIZ / archivo, N3 / archivo)
    # Adicional: las pruebas automatizadas que el README indica ejecutar (python -m pytest). Las del dashboard se
    # omiten aquí porque el dashboard está en la Carpeta N.º 2 (se ejecutan en el repositorio completo).
    copiar(RAIZ / "pruebas", N3 / "pruebas", shutil.ignore_patterns("__pycache__", "*.pyc", "test_dashboard*.py"))
    copiar(RAIZ / "pytest.ini", N3 / "pytest.ini")
    enlace(N3 / "enlace_repositorio_GitHub", REPOSITORIO, "Repositorio público del proyecto (código, datos y productos):")


def documento_enlaces() -> None:
    """Word con todos los enlaces del proyecto (requiere python-docx; si falta, lo avisa y sigue)."""
    try:
        from docx import Document
        from docx.enum.table import WD_TABLE_ALIGNMENT
        from docx.opc.constants import RELATIONSHIP_TYPE as RT
        from docx.oxml import OxmlElement
        from docx.oxml.ns import qn
        from docx.shared import Cm, Pt, RGBColor
    except ImportError:
        faltan.append("Word de enlaces: instala python-docx (pip install python-docx) o arma la entrega con un "
                      "Python que lo tenga")
        return
    import json
    res = json.loads((RAIZ / "salidas" / "resultados_04.json").read_text(encoding="utf-8"))
    azul, gris = RGBColor(0x1F, 0x3A, 0x8A), RGBColor(0x55, 0x5B, 0x6B)

    d = Document()
    for s in d.sections:
        s.page_height, s.page_width = Cm(29.7), Cm(21.0)
        s.top_margin = s.bottom_margin = Cm(2.2)
        s.left_margin = s.right_margin = Cm(2.3)
    normal = d.styles["Normal"]
    normal.font.name, normal.font.size = "Calibri", Pt(11)
    normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Calibri")
    normal.paragraph_format.space_after = Pt(4)

    def parrafo(texto="", tam=11, negrita=False, color=None, cursiva=False, antes=0, despues=4):
        p = d.add_paragraph()
        p.paragraph_format.space_before, p.paragraph_format.space_after = Pt(antes), Pt(despues)
        if texto:
            r = p.add_run(texto)
            r.font.size, r.bold, r.italic = Pt(tam), negrita, cursiva
            if color:
                r.font.color.rgb = color
        return p

    def enlace_en(p, url, texto=None, tam=10.5):
        rid = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
        h = OxmlElement("w:hyperlink")
        h.set(qn("r:id"), rid)
        r = OxmlElement("w:r")
        rpr = OxmlElement("w:rPr")
        for etiqueta, val in (("w:color", "1D4ED8"), ("w:u", "single"), ("w:sz", str(int(tam * 2)))):
            e = OxmlElement(etiqueta)
            e.set(qn("w:val"), val)
            rpr.append(e)
        r.append(rpr)
        t = OxmlElement("w:t")
        t.text = texto or url
        t.set(qn("xml:space"), "preserve")
        r.append(t)
        h.append(r)
        p._p.append(h)

    def sombrear(celda, color):
        shd = OxmlElement("w:shd")
        for k, v in (("w:val", "clear"), ("w:color", "auto"), ("w:fill", color)):
            shd.set(qn(k), v)
        celda._tc.get_or_add_tcPr().append(shd)

    def tabla(encabezados, filas, anchos):
        t = d.add_table(rows=1, cols=len(encabezados))
        t.style, t.alignment, t.autofit = "Table Grid", WD_TABLE_ALIGNMENT.CENTER, False
        for celda, texto, ancho in zip(t.rows[0].cells, encabezados, anchos):
            celda.width = Cm(ancho)
            sombrear(celda, "1F3A8A")
            r = celda.paragraphs[0].add_run(texto)
            r.bold, r.font.size, r.font.color.rgb = True, Pt(10), RGBColor(0xFF, 0xFF, 0xFF)
        for i, fila in enumerate(filas):
            celdas = t.add_row().cells
            for celda, valor, ancho in zip(celdas, fila, anchos):
                celda.width = Cm(ancho)
                if i % 2:
                    sombrear(celda, "EEF2FB")
                p = celda.paragraphs[0]
                if isinstance(valor, tuple):          # (url, texto visible)
                    enlace_en(p, *valor)
                else:
                    r = p.add_run(valor)
                    r.font.size = Pt(10)
        return t

    parrafo("ENTREGA DE LA UNIDAD II · FINANZAS I (055D)", 9, True, gris, despues=2)
    parrafo("Enlaces del proyecto", 24, True, azul, despues=2)
    parrafo("Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones, 2022-2026",
            11, False, gris, cursiva=True, despues=8)
    datos = [("Estudiante", "Diego Sebastián Aliaga Damián"), ("Código", "2024200481M"),
             ("Docente", "Dr. Ciro Iván Machacuay Meza"),
             ("Curso", "Finanzas I (055D), Unidad II · Facultad de Economía, UNCP"), ("Entrega", "6 de diciembre de 2026")]
    t = d.add_table(rows=0, cols=2)
    t.autofit = False
    for k, v in datos:
        c = t.add_row().cells
        c[0].width, c[1].width = Cm(3.2), Cm(13.2)
        r = c[0].paragraphs[0].add_run(k)
        r.bold, r.font.size, r.font.color.rgb = True, Pt(10), gris
        c[1].paragraphs[0].add_run(v).font.size = Pt(10.5)

    parrafo("1. Enlaces principales", 14, True, azul, antes=10, despues=5)
    tabla(["Recurso", "Enlace", "Qué contiene"], [
        ["Repositorio en GitHub", (REPOSITORIO, "github.com/Diego-Aliaga-Damian/finanzas1-u2-crowdfunding-peru"),
         "Código, datos crudos y procesados, salidas, artículo, productos y pruebas."],
        ["Dashboard FinCrowd Perú", (DASHBOARD, "fincrowd-peru-diego-aliaga.streamlit.app"),
         "Dashboard interactivo de doce páginas, con filtros y descargas."],
        ["Portal de entrega", (PORTAL, "diego-aliaga-damian.github.io/finanzas1-u2-crowdfunding-peru"),
         "Todos los productos, la base de datos y el código en una página."],
        ["Recorrido guiado", (PORTAL + "escritorio.html", "…/finanzas1-u2-crowdfunding-peru/escritorio.html"),
         "Versión amigable del portal: el trabajo explicado en cinco pasos."],
    ], [3.6, 6.6, 6.2])
    parrafo("Si el dashboard muestra «This app has gone to sleep», pulse «Yes, get this app back up!» y espere unos "
            "30 segundos.", 9.5, False, gris, cursiva=True, antes=4)

    parrafo("2. Descargas directas", 14, True, azul, antes=9, despues=5)
    descargas = [("Artículo (LaTeX, PDF)", "Aliaga_Damian_articulo_FPF_Peru.pdf"),
                 ("Artículo (Typst, PDF)", "Aliaga_Damian_articulo_FPF_Peru_typst.pdf"),
                 ("Beamer para proyectar", "Aliaga_Damian_beamer.pdf"),
                 ("Beamer para imprimir", "Aliaga_Damian_beamer_para_imprimir.pdf"),
                 ("Póster del artículo (A0)", "Aliaga_Damian_poster_articulo.pdf"),
                 ("20 pósteres del estado del arte (ZIP)", "Aliaga_Damian_posteres_20_articulos.zip"),
                 ("Base de datos procesada (CSV)", "datos_procesados_2024200481M.csv"),
                 ("Guía completa del proyecto (PDF)", "Guia_completa_del_proyecto.pdf")]
    tabla(["Documento", "Enlace"], [[n, (PORTAL + "archivos/" + f, f)] for n, f in descargas], [6.0, 10.4])

    parrafo("3. Verificación de la base de datos", 14, True, azul, antes=9, despues=5)
    parrafo("La huella SHA-256 identifica el archivo entregado: si se recalcula sobre el CSV y coincide con este "
            "valor (el mismo que declara el README), la base no se modificó.", 10.5, despues=6)
    huellas = tabla(["Archivo", "SHA-256"], [
        ["datos_procesados_2024200481M.csv", res["sha256_base_procesada"]],
        ["datos_procesados_2024200481M_empresas.csv", res["econometria"]["sha256_base_empresas"]],
    ], [6.9, 9.5])
    for fila in huellas.rows[1:]:
        fila.cells[0].paragraphs[0].runs[0].font.size = Pt(9)
        r = fila.cells[1].paragraphs[0].runs[0]
        r.font.name, r.font.size = "Consolas", Pt(7)
        r._element.rPr.rFonts.set(qn("w:hAnsi"), "Consolas")
    parrafo("Los 20 artículos de terceros y sus traducciones van solo en la carpeta comprimida (N.º 1), por derechos "
            "de autor; en los enlaces públicos figura su referencia y su DOI.", 9.5, False, gris, cursiva=True, antes=10)
    d.core_properties.title, d.core_properties.author = "Enlaces del proyecto", "Diego Sebastián Aliaga Damián"
    d.save(WORD)


def contar(carpeta: Path, patron: str = "*.pdf") -> int:
    return len(list(carpeta.glob(patron))) if carpeta.exists() else 0


def verificacion() -> list[tuple[str, str, bool]]:
    originales = sorted(p.stem for p in (N1 / "Articulos_20_ingles_Q1_Q2").glob("*.pdf"))
    traducidos = {p.stem.removesuffix("_es") for p in (N1 / "Articulos_20_traducidos_espanol").glob("*.pdf")}
    sin_traduccion = [o for o in originales if o not in traducidos]
    filas = [
        ("N1 · Artículo (journal) en LaTeX, en PDF", "sí" if (N1 / "Aliaga_Damian_articulo_FPF_Peru.pdf").exists() else "NO",
         (N1 / "Aliaga_Damian_articulo_FPF_Peru.pdf").exists()),
        ("N1 · Beamer en PDF", "sí" if (N1 / "Aliaga_Damian_beamer.pdf").exists() else "NO",
         (N1 / "Aliaga_Damian_beamer.pdf").exists()),
        ("N1 · Póster del artículo en PDF", "sí" if (N1 / "Aliaga_Damian_poster_articulo.pdf").exists() else "NO",
         (N1 / "Aliaga_Damian_poster_articulo.pdf").exists()),
        ("N1 · 20 pósteres en español", f"{contar(N1 / 'Posteres_20_articulos_espanol')}/20",
         contar(N1 / "Posteres_20_articulos_espanol") == 20),
        ("N1 · 20 artículos en inglés", f"{len(originales)}/20", len(originales) == 20),
        ("N1 · Los mismos artículos traducidos", f"{len(originales) - len(sin_traduccion)}/20",
         len(originales) == 20 and not sin_traduccion),
        ("N1 · Adicional: artículo en Typst y enlace del dashboard",
         "sí" if (N1 / "Aliaga_Damian_articulo_FPF_Peru_typst.pdf").exists() else "NO",
         (N1 / "Aliaga_Damian_articulo_FPF_Peru_typst.pdf").exists()),
        ("N2 · Templates: journal, póster, Beamer", "sí", all((N2 / d).exists() for d in
                                                       ("1_journal_LaTeX", "2_poster_articulo_LaTeX", "3_beamer_LaTeX"))),
        ("N2 · Templates de los 20 pósteres", f"{contar(N2 / '4_posteres_20_articulos_LaTeX' / 'articulos', '*.tex')}/20",
         contar(N2 / "4_posteres_20_articulos_LaTeX" / "articulos", "*.tex") == 20),
        ("N3 · /codigo con los cuatro scripts", f"{sum((N3 / 'codigo' / f'{s}.py').exists() for s in ('01_extraccion_api', '02_scraping_web', '03_limpieza_datos', '04_analisis'))}/4",
         all((N3 / "codigo" / f"{s}.py").exists() for s in ("01_extraccion_api", "02_scraping_web", "03_limpieza_datos", "04_analisis"))),
        ("N3 · /datos_crudos, /datos_procesados, /salidas", "sí",
         all((N3 / d).exists() for d in ("datos_crudos", "datos_procesados", "salidas"))),
        ("N3 · diccionario, README, requirements, .env.example, log, incidencias, enlace", "sí",
         all((N3 / f).exists() for f in ("diccionario_variables.md", "README.md", "requirements.txt", ".env.example",
                                          "log_ejecucion.txt", "incidencias_fuente.md", "enlace_repositorio_GitHub.txt"))),
    ]
    if sin_traduccion and len(sin_traduccion) < len(originales):
        faltan.append("Sin traducción: " + ", ".join(sin_traduccion))
    return filas


def comprimir() -> None:
    if ZIP.exists():
        ZIP.unlink()
    with zipfile.ZipFile(ZIP, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(GENERAL.rglob("*")):
            if f.is_file():
                z.write(f, f.relative_to(ENTREGAS).as_posix())
    print(f"\nZIP: {ZIP.relative_to(RAIZ).as_posix()} ({ZIP.stat().st_size / 1e6:.1f} MB)")


def main() -> int:
    if GENERAL.exists():
        shutil.rmtree(GENERAL)  # solo la carpeta generada por este script
    productos()
    desarrollo()
    codigo_y_datos()
    documento_enlaces()
    filas = verificacion()
    filas.append(("General · Word con los enlaces del proyecto", "sí" if WORD.exists() else "NO", WORD.exists()))
    (GENERAL / "LEEME.txt").write_text(
        "Finanzas I (055D), Unidad II, tema N.º 96. Diego Sebastián Aliaga Damián (2024200481M).\n"
        "Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones, 2022-2026\n\n"
        f"N1_Productos     productos en PDF, los 20 artículos con sus traducciones y el enlace del dashboard\n"
        f"N2_Desarrollo    templates LaTeX y Typst y el código del dashboard\n"
        f"N3_Base_de_datos_y_codigo   código, datos crudos y procesados, salidas y documentación\n\n"
        f"Dashboard: {DASHBOARD}\nRepositorio: {REPOSITORIO}\nPortal de entrega: {PORTAL}\n"
        f"Todos los enlaces: {WORD.name}\n", encoding="utf-8")
    print(f"Carpeta: {GENERAL.relative_to(RAIZ).as_posix()}\n")
    for etiqueta, valor, ok in filas:
        print(f"  [{'OK' if ok else '..'}] {etiqueta}: {valor}")
    for f in faltan:
        print(f"  Falta: {f}")
    if "--zip" in sys.argv:
        comprimir()
    return 0


if __name__ == "__main__":
    sys.exit(main())
