# Diego Sebastián Aliaga Damián
# 2024200481M
# Tema 96: Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones
# Fecha: 2026-11-15
"""Arma la carpeta de entrega de la Unidad II según el numeral 2.5 de la consigna (y, con --zip, el comprimido).

Mismo estilo que la entrega de la Unidad I: carpeta general con los nombres y apellidos completos y tres
subcarpetas, una carpeta en mayúsculas por producto y archivos con el nombre completo:
    Productos ...               JOURNAL, BEAMER, POSTER DE JOURNAL, POSTERES DE ARTICULOS, ARTICULOS (en inglés),
                                ARTICULOS TRADUCIDOS AL ESPAÑOL y DASHBOARD
    Desarrollo ...              TEMPLATE JOURNAL, TEMPLATE POSTER JOURNAL, TEMPLATE BEAMER, TEMPLATE DE POSTERES (un
                                .zip por póster), TEMPLATE JOURNAL TYPST y CODIGO DEL DASHBOARD
    Base de datos y codigo ...  /codigo, /datos_crudos, /datos_procesados, /salidas (nombres literales de la consigna,
                                sin sufijos), diccionario, README.md, requirements.txt, .env.example, log_ejecucion.txt,
                                incidencias_fuente.md, pruebas y enlace de GitHub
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
# Carpetas y archivos con los nombres y apellidos completos (2.5), los apellidos primero como en el ZIP (2.3):
# en la ficha de la Unidad I el docente observó un «archivo nombrado con los nombres antes que los apellidos».
APELLIDOS = "ALIAGA DAMIAN DIEGO SEBASTIAN"
NOMBRES = APELLIDOS
GENERAL = ENTREGAS / f"{NOMBRES} UNIDAD-II"
ANTERIORES = [ENTREGAS / "DIEGO_SEBASTIAN_ALIAGA_DAMIAN",       # estructuras anteriores generadas por este
              ENTREGAS / "DIEGO SEBASTIAN ALIAGA DAMIAN UNIDAD-II"]  # script; se borran al volver a armar
ZIP = ENTREGAS / "ALIAGA_DAMIAN_DIEGO_SEBASTIAN_UNIDAD-II.zip"   # «APELLIDOS_NOMBRES_UNIDAD-II.zip» (2.3)
N1 = GENERAL / f"Productos {NOMBRES}"
N2 = GENERAL / f"Desarrollo {NOMBRES}"
N3 = GENERAL / f"Base de datos y codigo {NOMBRES}"
JOURNAL, BEAMER, POSTER = N1 / f"JOURNAL {NOMBRES}", N1 / f"BEAMER {NOMBRES}", N1 / f"POSTER DE JOURNAL {NOMBRES}"
POSTERES, INGLES = N1 / f"POSTERES DE ARTICULOS {NOMBRES}", N1 / f"ARTICULOS {NOMBRES}"
TRADUCIDOS = N1 / f"ARTICULOS TRADUCIDOS AL ESPAÑOL {NOMBRES}"
REPOSITORIO = "https://github.com/Diego-Aliaga-Damian/finanzas1-u2-crowdfunding-peru"
DASHBOARD = "https://fincrowd-peru-diego-aliaga.streamlit.app/"
PORTAL = "https://diego-aliaga-damian.github.io/finanzas1-u2-crowdfunding-peru/"
WORD = GENERAL / f"ENLACES DEL PROYECTO {APELLIDOS}.docx"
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


def articulos_numerados() -> list[tuple[int, str, Path]]:
    """(N.º, clave de la bibliografía, PDF original) a partir de los nombres NN_Apellido_Año.pdf."""
    import re
    out = []
    for p in sorted((ARTICULOS / "1_originales_ingles").glob("[0-9][0-9]_*.pdf")):
        n, resto = p.stem.split("_", 1)
        out.append((int(n), re.sub(r"[^a-z0-9]", "", resto.lower()), p))
    return out


def indice_articulos(destino: Path) -> None:
    """Índice de los 20 artículos (los PDF van numerados, como en la Unidad I)."""
    import re
    bib = (RAIZ / "articulo" / "referencias.bib").read_text(encoding="utf-8")
    filas = []
    for n, clave, _ in articulos_numerados():
        m = re.search(r"@\w+\{" + re.escape(clave) + r",(.*?)\n\}", bib, re.S)
        campo = lambda c: re.sub(r"[{}]", "", (re.search(rf"\b{c}\s*=\s*\{{(.*?)\}},?\s*\n", m.group(1), re.S | re.I) or [None, ""])[1]).replace("\\&", "&") if m else ""
        autores = [a.split(",")[0].strip() for a in re.split(r"\s+and\s+", campo("author"))]
        ref = autores[0] if len(autores) == 1 else f"{autores[0]} y {autores[1]}" if len(autores) == 2 else f"{autores[0]} et al."
        cuartil = "Q2" if clave == "alvarezfranco2026" else "Q1"
        filas.append(f"ARTICULO {n:<2}  {ref} ({campo('year')}). {campo('title')}. {campo('journal')} ({cuartil}). "
                     f"https://doi.org/{campo('DOI')}")
    destino.write_text("Índice de los 20 artículos del estado del arte (journals Q1 y Q2; cuartil verificado en SCImago, SJR).\n"
                       "El mismo número identifica el artículo en inglés, su traducción al español y su póster.\n\n"
                       + "\n".join(filas) + "\n", encoding="utf-8")


def productos() -> None:
    copiar(RAIZ / "articulo" / "articulo.pdf", JOURNAL / f"JOURNAL {APELLIDOS}.pdf")
    copiar(RAIZ / "articulo_typst" / "articulo.pdf", JOURNAL / f"JOURNAL VERSION TYPST {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer.pdf", BEAMER / f"BEAMER {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer_impresion.pdf", BEAMER / f"BEAMER PARA IMPRIMIR {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "poster_articulo" / "poster_articulo.pdf", POSTER / f"POSTER JOURNAL {APELLIDOS}.pdf")
    for n, clave, original in articulos_numerados():
        copiar(RAIZ / "productos" / "posteres_articulos" / "pdf" / f"poster_{clave}.pdf", POSTERES / f"POSTER {n} {APELLIDOS}.pdf")
        copiar(original, INGLES / f"ARTICULO {n} INGLES {APELLIDOS}.pdf")
        traduccion = ARTICULOS / "2_traducciones_espanol" / f"{original.stem}_es.pdf"
        if traduccion.exists():
            copiar(traduccion, TRADUCIDOS / f"ARTICULO {n} TRADUCIDO {APELLIDOS}.pdf")
    INGLES.mkdir(parents=True, exist_ok=True)
    indice_articulos(INGLES / f"INDICE DE ARTICULOS {APELLIDOS}.txt")
    (N1 / f"DASHBOARD {NOMBRES}").mkdir(parents=True, exist_ok=True)
    enlace(N1 / f"DASHBOARD {NOMBRES}" / f"DASHBOARD {APELLIDOS}", DASHBOARD,
           "Dashboard interactivo del artículo (FinCrowd Perú), publicado en Streamlit Community Cloud:")


COMPILADOS = {"articulo.pdf", "beamer.pdf", "beamer_impresion.pdf", "poster_articulo.pdf"}
AUXILIARES = (".pyc", ".aux", ".log", ".bbl", ".bcf", ".blg", ".run.xml", ".out", ".toc", ".nav", ".snm", ".fls",
              ".fdb_latexmk", ".synctex.gz", ".vrb")


def comprimir_carpeta(archivos: list[tuple[Path, str]], destino: Path, leeme: str) -> None:
    """Template comprimido, un .zip por template como en la Unidad I: [(origen, ruta dentro del .zip)].

    Dentro del .zip se respetan las rutas del repositorio (articulo/, salidas/, productos/...), de modo que el
    template compila solo, sin el resto del proyecto; LEEME.txt dice cómo. Se comprime (y no se deja como carpeta)
    porque esas rutas internas, sumadas a los nombres completos de las carpetas, pasarían de 260 caracteres al
    descomprimir la entrega en Windows."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    ignorar = {"__pycache__", "descargas"}
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("LEEME.txt", leeme)
        for origen, dentro in archivos:
            if not origen.exists():
                faltan.append(f"No existe {origen.relative_to(RAIZ).as_posix()}")
                continue
            if origen.is_file():
                z.write(origen, dentro)
                continue
            for f in sorted(origen.rglob("*")):
                if (f.is_file() and not ignorar & set(f.relative_to(origen).parts) and f.name not in COMPILADOS
                        and f.name != ".gitkeep" and not f.name.endswith(AUXILIARES)):
                    z.write(f, f"{dentro}/{f.relative_to(origen).as_posix()}")


def desarrollo() -> None:
    art, prod, sal = RAIZ / "articulo", RAIZ / "productos", RAIZ / "salidas"
    logos = [(prod / "posteres_articulos" / "img" / f, f"productos/posteres_articulos/img/{f}")
             for f in ("logo_uncp.png", "logo_facultad.png")]
    cifras = [(art / "generado", "articulo/generado"), (art / "referencias.bib", "articulo/referencias.bib")]
    salidas = [(sal / "figuras", "salidas/figuras"), (sal / "tablas", "salidas/tablas")]
    pie = (f"\nLas tablas, figuras y cifras (salidas/ y articulo/generado/) las genera codigo/04_analisis.py; aquí van\n"
           f"copiadas para que el template compile solo. Repositorio completo: {REPOSITORIO}\n")
    latex = "pdflatex {0}  ->  biber {0}  ->  pdflatex {0}  ->  pdflatex {0}"

    comprimir_carpeta([(art / "articulo.tex", "articulo/articulo.tex"), (art / "secciones", "articulo/secciones"),
                       *cifras, *salidas, *logos], N2 / f"TEMPLATE JOURNAL {NOMBRES}" / f"TEMPLATE JOURNAL {APELLIDOS}.zip",
                      "Template del journal (LaTeX, APA 7). Compilar dentro de la carpeta articulo/:\n  "
                      + latex.format("articulo") + "\n" + pie)
    comprimir_carpeta([(prod / "poster_articulo" / "poster_articulo.tex", "productos/poster_articulo/poster_articulo.tex"),
                       *cifras, *salidas, *logos],
                      N2 / f"TEMPLATE POSTER JOURNAL {NOMBRES}" / f"TEMPLATE POSTER JOURNAL {APELLIDOS}.zip",
                      "Template del póster del journal (A0). Compilar dentro de productos/poster_articulo/:\n  "
                      + latex.format("poster_articulo") + "\n" + pie)
    comprimir_carpeta([(prod / "beamer", "productos/beamer"), *cifras, *salidas, *logos],
                      N2 / f"TEMPLATE BEAMER {NOMBRES}" / f"TEMPLATE BEAMER {APELLIDOS}.zip",
                      "Template del Beamer. Compilar dentro de productos/beamer/ (dos pasadas, por el contador):\n"
                      "  pdflatex beamer             (para proyectar)\n"
                      "  pdflatex beamer_impresion   (una diapositiva por hoja, para imprimir)\n" + pie)
    base = prod / "posteres_articulos"
    figuras = ["f1_monto_mensual_por_plataforma", "f2_publicados_financiados_colocacion",
               "f3_tasas_credito_tradicional", "f4_costo_intermediacion_implicito"]
    import re
    for n, clave, _ in articulos_numerados():
        tex = base / "articulos" / f"{clave}.tex"
        m = re.search(r"FiguraPeru\}?\{(\d)\}", tex.read_text(encoding="utf-8")) if tex.exists() else None
        figura = figuras[int(m.group(1)) - 1] if m else None
        if figura is None:
            faltan.append(f"Sin figura del Perú en el póster {clave}")
        comprimir_carpeta([(base / "plantilla_poster.tex", "productos/posteres_articulos/plantilla_poster.tex"),
                           (tex, f"productos/posteres_articulos/articulos/{clave}.tex"), *logos, *cifras,
                           *([(sal / "figuras" / f"{figura}.pdf", f"salidas/figuras/{figura}.pdf")] if figura else [])],
                          N2 / f"TEMPLATE DE POSTERES {NOMBRES}" / f"TEMPLATE POSTER {n} {APELLIDOS}.zip",
                          f"Template del póster {n} (artículo {clave}). La plantilla es común a los 20 pósteres y el\n"
                          f"contenido está en articulos/{clave}.tex. Compilar dentro de productos/posteres_articulos/:\n"
                          f'  pdflatex -jobname=poster_{clave} "\\def\\articulo{{{clave}}}\\input{{plantilla_poster}}"\n'
                          f"  biber poster_{clave}\n"
                          f'  pdflatex -jobname=poster_{clave} "\\def\\articulo{{{clave}}}\\input{{plantilla_poster}}"\n'
                          + pie)
    typst = RAIZ / "articulo_typst"
    comprimir_carpeta([(typst / f, f"articulo_typst/{f}") for f in ("articulo.typ", "estilo.typ", "generado", "secciones")]
                      + [(sal / "figuras", "salidas/figuras"), *logos],
                      N2 / f"TEMPLATE JOURNAL TYPST {NOMBRES}" / f"TEMPLATE JOURNAL TYPST {APELLIDOS}.zip",
                      "Versión Typst del mismo journal. Compilar desde la carpeta que contiene articulo_typst/:\n"
                      "  typst compile articulo_typst/articulo.typ --root .\n" + pie)
    comprimir_carpeta([(RAIZ / "dashboard", "dashboard"), (RAIZ / ".streamlit" / "config.toml", ".streamlit/config.toml")],
                      N2 / f"CODIGO DEL DASHBOARD {NOMBRES}" / f"CODIGO DEL DASHBOARD {APELLIDOS}.zip",
                      "Código del dashboard interactivo (Streamlit). Lee datos_procesados/, salidas/ y articulo_typst/\n"
                      "generado/ del repositorio, así que se ejecuta desde el repositorio completo:\n"
                      "  pip install -r dashboard/requirements.txt\n  streamlit run dashboard/app.py\n"
                      f"Publicado en {DASHBOARD}\nRepositorio: {REPOSITORIO}\n")
    (N2 / f"LEEME DESARROLLO {APELLIDOS}.txt").write_text(
        "Fuentes (templates) de los productos, un .zip por template como en la Unidad I. Cada .zip lleva, con las\n"
        "mismas rutas del repositorio, las tablas, figuras y cifras que lee, así que compila solo; su LEEME.txt\n"
        "dice cómo. Conviene descomprimirlo en una carpeta de ruta corta (p. ej., C:\\templates).\n\n"
        "TEMPLATE JOURNAL          articulo/articulo.tex (pdflatex + biber), referencias.bib y secciones/\n"
        "TEMPLATE POSTER JOURNAL   productos/poster_articulo/poster_articulo.tex (póster A0 del journal)\n"
        "TEMPLATE BEAMER           productos/beamer/beamer.tex (proyectar) y beamer_impresion.tex (para imprimir)\n"
        "TEMPLATE DE POSTERES      un .zip por póster, con el mismo número del artículo (ARTICULO N = POSTER N):\n"
        "                          plantilla_poster.tex común y articulos/<clave>.tex con el contenido\n"
        "TEMPLATE JOURNAL TYPST    versión Typst del mismo journal (adicional)\n"
        f"CODIGO DEL DASHBOARD      dashboard/app.py (adicional), publicado en {DASHBOARD}\n\n"
        f"Repositorio completo: {REPOSITORIO}\n",
        encoding="utf-8")


def codigo_y_datos() -> None:
    for carpeta in ("codigo", "datos_crudos", "datos_procesados", "salidas"):
        copiar(RAIZ / carpeta, N3 / carpeta, shutil.ignore_patterns("__pycache__", "*.pyc", ".gitkeep"))
    for archivo in ("diccionario_variables.md", "README.md", "requirements.txt", ".env.example", "log_ejecucion.txt",
                    "incidencias_fuente.md"):
        copiar(RAIZ / archivo, N3 / archivo)
    # Adicional: las pruebas automatizadas que el README indica ejecutar (python -m pytest). Las del dashboard y las
    # del portal se omiten porque esas carpetas no van aquí (se ejecutan en el repositorio completo): así todas las
    # pruebas entregadas pasan dentro de esta carpeta, que es donde el docente reejecuta el código.
    copiar(RAIZ / "pruebas", N3 / "pruebas",
           shutil.ignore_patterns("__pycache__", "*.pyc", "test_dashboard*.py", "test_portal*.py"))
    copiar(RAIZ / "pytest.ini", N3 / "pytest.ini")
    enlace(N3 / f"ENLACE DEL REPOSITORIO GITHUB {APELLIDOS}", REPOSITORIO,
           "Repositorio público del proyecto (código, datos y productos):")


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
    parrafo("Los 20 artículos de terceros y sus traducciones van solo en la carpeta comprimida (Productos), por derechos "
            "de autor; en los enlaces públicos figura su referencia y su DOI.", 9.5, False, gris, cursiva=True, antes=10)
    d.core_properties.title, d.core_properties.author = "Enlaces del proyecto", "Diego Sebastián Aliaga Damián"
    d.save(WORD)


def contar(carpeta: Path, patron: str = "*.pdf") -> int:
    return len(list(carpeta.glob(patron))) if carpeta.exists() else 0


def verificacion() -> list[tuple[str, str, bool]]:
    originales = sorted(p.stem.split(" ")[1] for p in INGLES.glob("ARTICULO * INGLES *.pdf"))
    traducidos = {p.stem.split(" ")[1] for p in TRADUCIDOS.glob("ARTICULO * TRADUCIDO *.pdf")}
    sin_traduccion = [o for o in originales if o not in traducidos]
    existe = lambda p: ("sí" if p.exists() else "NO", p.exists())
    filas = [
        ("Productos · Journal (LaTeX) en PDF", *existe(JOURNAL / f"JOURNAL {APELLIDOS}.pdf")),
        ("Productos · Beamer en PDF", *existe(BEAMER / f"BEAMER {APELLIDOS}.pdf")),
        ("Productos · Póster del journal en PDF", *existe(POSTER / f"POSTER JOURNAL {APELLIDOS}.pdf")),
        ("Productos · 20 pósteres en español", f"{contar(POSTERES)}/20", contar(POSTERES) == 20),
        ("Productos · 20 artículos en inglés", f"{len(originales)}/20", len(originales) == 20),
        ("Productos · Los mismos artículos traducidos", f"{len(originales) - len(sin_traduccion)}/20",
         len(originales) == 20 and not sin_traduccion),
        ("Productos · Adicional: journal en Typst y enlace del dashboard",
         *existe(JOURNAL / f"JOURNAL VERSION TYPST {APELLIDOS}.pdf")),
        ("Desarrollo · Templates: journal, póster, Beamer", "sí", all(contar(N2 / f"TEMPLATE {t} {NOMBRES}", "*.zip") == 1
                                                                   for t in ("JOURNAL", "POSTER JOURNAL", "BEAMER"))),
        ("Desarrollo · Templates de los 20 pósteres", f"{contar(N2 / f'TEMPLATE DE POSTERES {NOMBRES}', '*.zip')}/20",
         contar(N2 / f"TEMPLATE DE POSTERES {NOMBRES}", "*.zip") == 20),
        ("Base de datos y codigo · /codigo con los cuatro scripts", f"{sum((N3 / 'codigo' / f'{s}.py').exists() for s in ('01_extraccion_api', '02_scraping_web', '03_limpieza_datos', '04_analisis'))}/4",
         all((N3 / "codigo" / f"{s}.py").exists() for s in ("01_extraccion_api", "02_scraping_web", "03_limpieza_datos", "04_analisis"))),
        ("Base de datos y codigo · /datos_crudos, /datos_procesados, /salidas", "sí",
         all((N3 / d).exists() for d in ("datos_crudos", "datos_procesados", "salidas"))),
        ("Base de datos y codigo · diccionario, README, requirements, .env.example, log, incidencias, enlace", "sí",
         all((N3 / f).exists() for f in ("diccionario_variables.md", "README.md", "requirements.txt", ".env.example",
                                          "log_ejecucion.txt", "incidencias_fuente.md",
                                          f"ENLACE DEL REPOSITORIO GITHUB {APELLIDOS}.txt"))),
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
    for carpeta in [GENERAL, *ANTERIORES]:
        if carpeta.exists():
            shutil.rmtree(carpeta)  # solo las carpetas que genera este script
    productos()
    desarrollo()
    codigo_y_datos()
    documento_enlaces()
    filas = verificacion()
    filas.append(("General · Word con los enlaces del proyecto", "sí" if WORD.exists() else "NO", WORD.exists()))
    (GENERAL / f"LEEME {APELLIDOS}.txt").write_text(
        "Finanzas I (055D), Unidad II, tema N.º 96. Diego Sebastián Aliaga Damián (2024200481M).\n"
        "Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones, 2022-2026\n\n"
        f"Productos               journal, Beamer, póster, 20 pósteres, los 20 artículos con su traducción y el dashboard\n"
        f"Desarrollo              templates del journal, el póster, el Beamer y los 20 pósteres (comprimidos)\n"
        f"Base de datos y codigo  /codigo, /datos_crudos, /datos_procesados, /salidas y la documentación\n\n"
        f"El journal es JOURNAL {APELLIDOS}.pdf (LaTeX, consigna 2.3). JOURNAL VERSION TYPST es una copia\n"
        f"adicional del mismo artículo, con el mismo texto y las mismas cifras, compuesta en Typst.\n\n"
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
