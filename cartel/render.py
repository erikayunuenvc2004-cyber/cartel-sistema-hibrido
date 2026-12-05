"""Imágenes fijas de los modelos 3D y PDF de impresión, con Playwright (Chromium)."""
import base64
import pathlib
import shutil

from playwright.sync_api import sync_playwright


def _navegador(p):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    if chrome:
        return p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
    for canal in ("chrome", "msedge"):          # Windows: el Chrome o el Edge instalados
        try:
            return p.chromium.launch(channel=canal)
        except Exception:
            pass
    return p.chromium.launch()


def imagenes_modelos(raiz: pathlib.Path, modelos):
    """Guarda assets/img/modelo_<nombre>.png (grande, con etiquetas) y _mini.png (sin etiquetas)."""
    js = (raiz / "assets" / "modelos3d.js").as_uri()
    pagina = raiz / "build_tmp.html"
    fuente = (raiz / "assets" / "fuentes").as_uri()
    pagina.write_text("<!DOCTYPE html><meta charset='utf-8'><style>"
                      f"@font-face{{font-family:'PosterMono';src:url('{fuente}/AnonymousPro-Regular.ttf')}}"
                      f"@font-face{{font-family:'PosterMono';font-weight:700;src:url('{fuente}/AnonymousPro-Bold.ttf')}}</style>"
                      f"<body><script src='{js}'></script></body>", encoding="utf-8")
    with sync_playwright() as p:
        nav = _navegador(p)
        pg = nav.new_page()
        pg.goto(pagina.as_uri())
        pg.evaluate("Promise.all([document.fonts.load(\"700 20px PosterMono\"), document.fonts.load(\"20px PosterMono\")])")
        for i, m in enumerate(modelos):
            # el tamaño de cada imagen sigue la proporción de su marco en el cartel, y el modelo se encuadra solo
            grande = pg.evaluate(f"Modelos3D.snapshot('{m}', 2600, 3250, {{mono: true, aqua: true, margin: 0.93}})")
            mini = pg.evaluate(f"Modelos3D.snapshot('{m}', 900, 1550, {{labels:false, aqua: true, margin: 0.96, yaw:{-0.4 + i * 0.5}}})")
            for nombre, datos in [(f"modelo_{m}.png", grande), (f"modelo_{m}_mini.png", mini)]:
                (raiz / "assets" / "img" / nombre).write_bytes(base64.b64decode(datos.split(",", 1)[1]))
        nav.close()
    pagina.unlink()


def pdf(raiz: pathlib.Path, salida: pathlib.Path):
    with sync_playwright() as p:
        nav = _navegador(p)
        pg = nav.new_page()
        pg.emulate_media(media="print")
        pg.goto((raiz / "index.html").as_uri())
        pg.wait_for_load_state("networkidle")
        pg.evaluate("document.fonts.ready")
        pg.pdf(path=str(salida), width="900mm", height="1200mm", print_background=True, prefer_css_page_size=True,
               tagged=True, outline=True)  # PDF etiquetado: texto seleccionable y orden de lectura accesible
        nav.close()


def metadatos(ruta: pathlib.Path, titulo: str, autora: str, tema: str, claves: str):
    """Agrega título, autora, tema y palabras clave al PDF (lo que leen buscadores y lectores de pantalla)."""
    try:
        from pypdf import PdfReader, PdfWriter
    except ImportError:
        return
    escritor = PdfWriter(clone_from=PdfReader(str(ruta)))   # conserva la estructura etiquetada
    escritor.add_metadata({"/Title": titulo, "/Author": autora, "/Subject": tema, "/Keywords": claves})
    with open(ruta, "wb") as f:
        escritor.write(f)
