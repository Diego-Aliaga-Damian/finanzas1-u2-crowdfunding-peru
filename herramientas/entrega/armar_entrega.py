# Diego Sebastián Aliaga Damián
# 2024200481M
# Tema 96: Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones
# Fecha: 2026-11-15
"""Arma la carpeta de entrega de la Unidad II según el numeral 2.5 de la consigna (y, con --zip, el comprimido).

Estilo de la entrega de la Unidad I: carpeta general y tres subcarpetas con los nombres y apellidos completos
(apellidos primero), nombres en mayúsculas y el nombre completo en los productos principales:
    Productos ...               JOURNAL, JOURNAL TYPST, BEAMER, BEAMER IMPRESION, POSTER JOURNAL y DASHBOARD (con el
                                nombre completo) y las carpetas POSTERES DE ARTICULOS, ARTICULOS EN INGLES y
                                ARTICULOS TRADUCIDOS
    Desarrollo ...              TEMPLATE JOURNAL, TEMPLATE POSTER JOURNAL, TEMPLATE BEAMER, TEMPLATES DE POSTERES (un
                                .zip por póster), TEMPLATE JOURNAL TYPST y CODIGO DEL DASHBOARD
    Base de datos y codigo ...  /codigo, /datos_crudos, /datos_procesados, /salidas (nombres literales de la consigna,
                                sin sufijos), diccionario, README.md, requirements.txt, .env.example, log_ejecucion.txt,
                                incidencias_fuente.md, pruebas y enlace de GitHub
Rutas cortas para Windows (límite de 260 caracteres): ninguna ruta interna pasa de LIMITE_RUTA (para extraer) y,
fuera de la Carpeta N.º 3, ninguna pasa de LIMITE_ABRIR (para abrir con doble clic dentro del ZIP, donde Windows
antepone una ruta temporal de unos 115 caracteres).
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
# Los productos principales van sueltos en Productos, con el nombre completo; los numerados, en carpetas cortas.
JOURNAL = BEAMER = POSTER = N1
POSTERES, INGLES, TRADUCIDOS = N1 / "POSTERES DE ARTICULOS", N1 / "ARTICULOS EN INGLES", N1 / "ARTICULOS TRADUCIDOS"
PLANTILLAS_POSTERES = N2 / "TEMPLATES DE POSTERES"
# Ruta interna más larga admitida en el ZIP. Con la carpeta donde se descomprime (Descargas, Escritorio, OneDrive:
# 60 a 100 caracteres) queda por debajo del límite de 260 del Explorador de Windows. Lo más largo son los crudos de
# datos_crudos/smv_simv/incidencias (156), cuyo nombre lo pone 02_scraping_web.py y no se cambia (2.4.5).
LIMITE_RUTA = 160
# Fuera de la Carpeta N.º 3 (lo que se abre con doble clic dentro del ZIP): Windows copia el archivo a una ruta
# temporal de unos 115 caracteres; POSTER JOURNAL, con 146, no abrió el 30-nov y los de 143 o menos sí.
LIMITE_ABRIR = 130
REPOSITORIO = "https://github.com/Diego-Aliaga-Damian/finanzas1-u2-crowdfunding-peru"
DASHBOARD = "https://fincrowd-peru-diego-aliaga.streamlit.app/"
PORTAL = "https://diego-aliaga-damian.github.io/finanzas1-u2-crowdfunding-peru/"
# El Word de enlaces y el LEEME van dentro de Productos: la carpeta general lleva solo las tres subcarpetas (2.5).
WORD = N1 / f"ENLACES {APELLIDOS}.docx"
LEEME = N1 / f"LEEME {APELLIDOS}.txt"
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
    copiar(RAIZ / "articulo_typst" / "articulo.pdf", JOURNAL / f"JOURNAL TYPST {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer.pdf", BEAMER / f"BEAMER {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "beamer" / "beamer_impresion.pdf", BEAMER / f"BEAMER IMPRESION {APELLIDOS}.pdf")
    copiar(RAIZ / "productos" / "poster_articulo" / "poster_articulo.pdf", POSTER / f"POSTER JOURNAL {APELLIDOS}.pdf")
    for n, clave, original in articulos_numerados():
        copiar(RAIZ / "productos" / "posteres_articulos" / "pdf" / f"poster_{clave}.pdf", POSTERES / f"POSTER {n}.pdf")
        copiar(original, INGLES / f"ARTICULO {n} INGLES.pdf")
        traduccion = ARTICULOS / "2_traducciones_espanol" / f"{original.stem}_es.pdf"
        if traduccion.exists():
            copiar(traduccion, TRADUCIDOS / f"ARTICULO {n} TRADUCIDO.pdf")
    INGLES.mkdir(parents=True, exist_ok=True)
    indice_articulos(INGLES / "INDICE DE ARTICULOS.txt")
    enlace(N1 / f"DASHBOARD {APELLIDOS}", DASHBOARD,
           "Dashboard interactivo del artículo (FinCrowd Perú), publicado en Streamlit Community Cloud:")


AUXILIARES = (".pyc", ".aux", ".log", ".bbl", ".bcf", ".blg", ".run.xml", ".out", ".toc", ".nav", ".snm", ".fls",
              ".fdb_latexmk", ".synctex.gz", ".vrb")


def empaquetar(destino: Path, archivos: list[tuple[Path, str]], leeme: str,
               rutas: dict[str, list[tuple[str, str]]] | None = None, extra: dict[str, str] | None = None) -> None:
    """Template comprimido y autocontenido: un .zip que compila en su propia raíz (sirve también para Overleaf).

    archivos: [(origen, ruta dentro del .zip)]; las carpetas se recorren sin auxiliares de LaTeX ni cachés.
    rutas: {archivo dentro del .zip: [(ruta que usa en el repositorio, ruta en el template)]}. Las rutas
    relativas del repositorio (../salidas, ../../articulo...) se reescriben solo en la copia; si alguna ya no
    aparece en la fuente, se avisa en la lista de lo que falta."""
    destino.parent.mkdir(parents=True, exist_ok=True)
    pendientes = {k: list(v) for k, v in (rutas or {}).items()}
    with zipfile.ZipFile(destino, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("LEEME.txt", leeme.encode("utf-8"))
        for nombre, texto in (extra or {}).items():
            z.writestr(nombre, texto.encode("utf-8"))
        for origen, dentro in archivos:
            if not origen.exists():
                faltan.append(f"No existe {origen.relative_to(RAIZ).as_posix()}")
                continue
            lista = [(origen, dentro)] if origen.is_file() else [
                (f, f"{dentro}/{f.relative_to(origen).as_posix()}") for f in sorted(origen.rglob("*"))
                if f.is_file() and not {"__pycache__", "descargas"} & set(f.relative_to(origen).parts)
                and f.name != ".gitkeep" and not f.name.endswith(AUXILIARES)]
            for f, d in lista:
                if d not in pendientes:
                    z.write(f, d)
                    continue
                texto = f.read_text(encoding="utf-8")
                for viejo, nuevo in pendientes.pop(d):
                    if viejo not in texto:
                        faltan.append(f"{destino.name}: no se encontró «{viejo}» en {d}")
                    texto = texto.replace(viejo, nuevo)
                z.writestr(d, texto.encode("utf-8"))
    for d in pendientes:
        faltan.append(f"{destino.name}: no se incluyó {d}")


def desarrollo() -> None:
    import re
    art, prod, sal, typ = RAIZ / "articulo", RAIZ / "productos", RAIZ / "salidas", RAIZ / "articulo_typst"
    logos = [(prod / "posteres_articulos" / "img" / f, f"img/{f}") for f in ("logo_uncp.png", "logo_facultad.png")]
    figuras_pdf = [(f, f"figuras/{f.name}") for f in sorted((sal / "figuras").glob("*.pdf"))]
    figuras_png = [(f, f"figuras/{f.name}") for f in sorted((sal / "figuras").glob("*.png"))]
    tablas = [(f, f"tablas/{f.name}") for f in sorted((sal / "tablas").glob("*.tex"))]
    generado, bib = (art / "generado", "generado"), (art / "referencias.bib", "referencias.bib")
    cifras = ("{../../articulo/generado/cifras.tex}", "{generado/cifras.tex}")
    bib_rel = ("{../../articulo/referencias.bib}", "{referencias.bib}")
    pie = ("\nEs un proyecto autocontenido: las tablas, figuras y cifras (tablas/, figuras/, generado/) las genera\n"
           "codigo/04_analisis.py y van copiadas aquí; las rutas relativas del repositorio se adaptaron a esta carpeta.\n"
           "En Overleaf: Nuevo proyecto > Subir proyecto > este .zip (compilador pdfLaTeX; biber es el predeterminado).\n"
           f"Repositorio completo: {REPOSITORIO}\n")
    latex = "pdflatex {0}  ->  biber {0}  ->  pdflatex {0}  ->  pdflatex {0}"

    empaquetar(N2 / "TEMPLATE JOURNAL.zip",
               [(art / "articulo.tex", "articulo.tex"), (art / "secciones", "secciones"), generado, bib,
                *figuras_pdf, *tablas, *logos],
               "Template del journal (LaTeX, APA 7). Documento principal: articulo.tex. Compilar en esta carpeta:\n  "
               + latex.format("articulo") + "\n" + pie,
               {"articulo.tex": [("{../salidas/figuras/}", "{figuras/}"), ("{../salidas/tablas}", "{tablas}")],
                "secciones/00_portada.tex": [("../productos/posteres_articulos/img/", "img/")]})
    empaquetar(N2 / "TEMPLATE POSTER JOURNAL.zip",
               [(prod / "poster_articulo" / "poster_articulo.tex", "poster_articulo.tex"), generado, bib,
                *figuras_pdf, *logos],
               "Template del póster A0 del journal. Documento principal: poster_articulo.tex. Compilar en esta carpeta:\n  "
               + latex.format("poster_articulo") + "\n" + pie,
               {"poster_articulo.tex": [bib_rel, cifras,
                                        ("{../../salidas/figuras/}{../posteres_articulos/img/}", "{figuras/}{img/}")]})
    empaquetar(N2 / "TEMPLATE BEAMER.zip",
               [*[(prod / "beamer" / f, f) for f in ("beamer.tex", "beamer_impresion.tex", "beamer_estilo.tex",
                                                     "beamer_contenido.tex")], generado, *figuras_pdf, *logos],
               "Template del Beamer (10 diapositivas). Compilar en esta carpeta, dos pasadas por el contador:\n"
               "  pdflatex beamer             (para proyectar)\n"
               "  pdflatex beamer_impresion   (una diapositiva por hoja A4, para imprimir)\n" + pie,
               {"beamer_estilo.tex": [cifras, ("{../../salidas/figuras/}{../posteres_articulos/img/}", "{figuras/}{img/}")]})
    base = prod / "posteres_articulos"
    nombres_figura = ["f1_monto_mensual_por_plataforma", "f2_publicados_financiados_colocacion",
                      "f3_tasas_credito_tradicional", "f4_costo_intermediacion_implicito"]
    for n, clave, _ in articulos_numerados():
        tex = base / "articulos" / f"{clave}.tex"
        m = re.search(r"FiguraPeru\}?\{(\d)\}", tex.read_text(encoding="utf-8")) if tex.exists() else None
        figura = nombres_figura[int(m.group(1)) - 1] if m else None
        if figura is None:
            faltan.append(f"Sin figura del Perú en el póster {clave}")
        principal = f"poster_{clave}.tex"
        empaquetar(PLANTILLAS_POSTERES / f"TEMPLATE POSTER {n}.zip",
                   [(base / "plantilla_poster.tex", "plantilla_poster.tex"), (tex, f"articulos/{clave}.tex"),
                    (art / "generado" / "cifras.tex", "generado/cifras.tex"), bib, *logos,
                    *([(sal / "figuras" / f"{figura}.pdf", f"figuras/{figura}.pdf")] if figura else [])],
                   f"Template del póster {n} (artículo {n} de la carpeta de artículos; clave {clave}).\n"
                   f"Documento principal: {principal}, que carga la plantilla común (plantilla_poster.tex) con el\n"
                   f"contenido de articulos/{clave}.tex. Compilar en esta carpeta:\n  "
                   + latex.format(f"poster_{clave}").replace("  ->  pdflatex poster_" + clave + "\n", "\n") + "\n" + pie,
                   {"plantilla_poster.tex": [bib_rel, cifras, ("{../../salidas/figuras/}{img/}", "{figuras/}{img/}")]},
                   {principal: f"% Póster {n}: {clave}. Compilar con pdflatex y biber (ver LEEME.txt).\n"
                               f"\\def\\articulo{{{clave}}}\n\\input{{plantilla_poster}}\n"})
    empaquetar(N2 / "TEMPLATE JOURNAL TYPST.zip",
               [(typ / "articulo.typ", "articulo.typ"), (typ / "estilo.typ", "estilo.typ"), (typ / "generado", "generado"),
                (typ / "secciones", "secciones"), *figuras_png, *logos],
               "Versión Typst del mismo journal (adicional). Compilar en esta carpeta:\n"
               "  typst compile articulo.typ --root .\n"
               "En typst.app: Nuevo proyecto > subir los archivos de esta carpeta; documento principal articulo.typ.\n"
               + pie.split("En Overleaf")[0] + f"Repositorio completo: {REPOSITORIO}\n",
               {"articulo.typ": [('"/productos/posteres_articulos/img/', '"/img/')],
                "secciones/05_resultados.typ": [('"/salidas/figuras/', '"/figuras/')]})
    empaquetar(N2 / "CODIGO DEL DASHBOARD.zip",
               [(RAIZ / "dashboard", "dashboard"), (RAIZ / ".streamlit" / "config.toml", ".streamlit/config.toml")],
               "Código del dashboard interactivo (Streamlit, adicional). Lee datos_procesados/, salidas/ y\n"
               "articulo_typst/generado/ del repositorio, así que se ejecuta desde el repositorio completo:\n"
               "  pip install -r dashboard/requirements.txt\n  streamlit run dashboard/app.py\n"
               f"Publicado en {DASHBOARD}\nRepositorio: {REPOSITORIO}\n")
    (N2 / "LEEME DESARROLLO.txt").write_text(
        "Fuentes (templates) de los productos: un .zip por template, como en la Unidad I. Cada .zip es un proyecto\n"
        "autocontenido que compila en su propia carpeta (o en Overleaf, subiendo el .zip); su LEEME.txt dice cómo.\n\n"
        "TEMPLATE JOURNAL          articulo.tex (pdflatex + biber), referencias.bib, secciones/, tablas/ y figuras/\n"
        "TEMPLATE POSTER JOURNAL   poster_articulo.tex (póster A0 del journal)\n"
        "TEMPLATE BEAMER           beamer.tex (proyectar) y beamer_impresion.tex (para imprimir)\n"
        "TEMPLATES DE POSTERES     un .zip por póster, con el mismo número del artículo (ARTICULO N = POSTER N):\n"
        "                          poster_<clave>.tex carga la plantilla común con articulos/<clave>.tex\n"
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
    # la captura de pantalla que cita incidencias_fuente.md, con la misma ruta relativa
    copiar(RAIZ / "docs" / "captura_simv_afluenta_2022-06.png", N3 / "docs" / "captura_simv_afluenta_2022-06.png")
    enlace(N3 / "ENLACE DEL REPOSITORIO GITHUB", REPOSITORIO,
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


def rutas_cortas() -> tuple[str, bool]:
    """Rutas internas del ZIP: todas hasta LIMITE_RUTA (extraer) y, fuera de la Carpeta N.º 3, hasta LIMITE_ABRIR."""
    rutas = [f.relative_to(ENTREGAS).as_posix() for f in GENERAL.rglob("*") if f.is_file()]
    larga = max(rutas, key=len)
    abrir = max((r for r in rutas if not r.startswith(N3.relative_to(ENTREGAS).as_posix() + "/")), key=len)
    for r, lim in ((larga, LIMITE_RUTA), (abrir, LIMITE_ABRIR)):
        if len(r) > lim:
            faltan.append(f"Ruta de {len(r)} caracteres (máximo {lim}): {r}")
    return (f"máximo {len(larga)} (límite {LIMITE_RUTA}); fuera de la Carpeta N.º 3, {len(abrir)} (límite {LIMITE_ABRIR})",
            len(larga) <= LIMITE_RUTA and len(abrir) <= LIMITE_ABRIR)


def sin_rutas_del_repositorio() -> tuple[str, bool]:
    """Ningún .tex o .typ de los templates usa rutas que salgan de su propia carpeta (solo existen en el repositorio).

    LaTeX resuelve las rutas desde la carpeta donde se compila, así que todo «../» sale del template; Typst las
    resuelve desde cada archivo, así que «../generado» dentro de secciones/ es válido y solo cuenta si sale."""
    import posixpath
    import re
    restos = []
    for zp in sorted(N2.rglob("*.zip")):
        if zp.name.startswith("CODIGO"):
            continue
        with zipfile.ZipFile(zp) as z:
            for n in z.namelist():
                t = z.read(n).decode("utf-8") if n.endswith((".tex", ".typ")) else ""
                if n.endswith(".tex") and re.search(r"^[^%\n]*\.\./", t, re.M):
                    restos.append(f"{zp.name}:{n}")
                elif n.endswith(".typ") and (re.search(r'"/(salidas|productos)/', t) or any(
                        posixpath.normpath(posixpath.join(posixpath.dirname(n), r)).startswith("..")
                        for r in re.findall(r'"(\.\./[^"]*)"', t))):
                    restos.append(f"{zp.name}:{n}")
    if restos:
        faltan.append("Rutas del repositorio en los templates: " + ", ".join(restos))
    return ("ninguno" if not restos else f"{len(restos)} archivos"), not restos


def verificacion() -> list[tuple[str, str, bool]]:
    originales = sorted(p.stem.split(" ")[1] for p in INGLES.glob("ARTICULO * INGLES.pdf"))
    traducidos = {p.stem.split(" ")[1] for p in TRADUCIDOS.glob("ARTICULO * TRADUCIDO.pdf")}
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
         *existe(JOURNAL / f"JOURNAL TYPST {APELLIDOS}.pdf")),
        ("Desarrollo · Templates: journal, póster, Beamer", "sí",
         all((N2 / f"TEMPLATE {t}.zip").exists() for t in ("JOURNAL", "POSTER JOURNAL", "BEAMER"))),
        ("Desarrollo · Templates de los 20 pósteres", f"{contar(PLANTILLAS_POSTERES, '*.zip')}/20",
         contar(PLANTILLAS_POSTERES, "*.zip") == 20),
        ("Desarrollo · Templates sin rutas del repositorio (compilan solos)", *sin_rutas_del_repositorio()),
        ("Base de datos y codigo · /codigo con los cuatro scripts", f"{sum((N3 / 'codigo' / f'{s}.py').exists() for s in ('01_extraccion_api', '02_scraping_web', '03_limpieza_datos', '04_analisis'))}/4",
         all((N3 / "codigo" / f"{s}.py").exists() for s in ("01_extraccion_api", "02_scraping_web", "03_limpieza_datos", "04_analisis"))),
        ("Base de datos y codigo · /datos_crudos, /datos_procesados, /salidas", "sí",
         all((N3 / d).exists() for d in ("datos_crudos", "datos_procesados", "salidas"))),
        ("Base de datos y codigo · diccionario, README, requirements, .env.example, log, incidencias, enlace, captura", "sí",
         all((N3 / f).exists() for f in ("diccionario_variables.md", "README.md", "requirements.txt", ".env.example",
                                          "log_ejecucion.txt", "incidencias_fuente.md",
                                          "ENLACE DEL REPOSITORIO GITHUB.txt", "docs/captura_simv_afluenta_2022-06.png"))),
        ("General · Solo las tres subcarpetas en la carpeta general", "sí" if all(p.is_dir() for p in GENERAL.iterdir())
         else "NO", all(p.is_dir() for p in GENERAL.iterdir()) and len(list(GENERAL.iterdir())) == 3),
        ("General · Rutas para descomprimir en Windows", *rutas_cortas()),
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
    LEEME.write_text(
        "Finanzas I (055D), Unidad II, tema N.º 96. Diego Sebastián Aliaga Damián (2024200481M).\n"
        "Fintech y financiamiento participativo (crowdfunding) en el Perú: oferta y condiciones, 2022-2026\n\n"
        f"Productos               journal, Beamer, póster, 20 pósteres, los 20 artículos con su traducción y el dashboard\n"
        f"Desarrollo              templates del journal, el póster, el Beamer y los 20 pósteres (un .zip cada uno)\n"
        f"Base de datos y codigo  /codigo, /datos_crudos, /datos_procesados, /salidas y la documentación\n\n"
        f"El journal es JOURNAL {APELLIDOS}.pdf (LaTeX, consigna 2.3). JOURNAL TYPST es una copia adicional\n"
        f"del mismo artículo, con el mismo texto y las mismas cifras, compuesta en Typst. BEAMER IMPRESION tiene las\n"
        f"mismas 10 diapositivas en hojas A4, para imprimir las copias de los compañeros.\n\n"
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
