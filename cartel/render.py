"""Imágenes fijas de los modelos 3D y PDF de impresión, con Playwright (Chromium)."""
import base64
import pathlib
import shutil

from playwright.sync_api import sync_playwright


def _navegador(p):
    chrome = shutil.which("google-chrome") or shutil.which("chromium")
    return p.chromium.launch(executable_path=chrome, args=["--no-sandbox"]) if chrome else p.chromium.launch()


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
            grande = pg.evaluate(f"Modelos3D.snapshot('{m}', 2600, 2900, {{zoom: 1.02, mono: true, aqua: true}})")
            mini = pg.evaluate(f"Modelos3D.snapshot('{m}', 900, 760, {{labels:false, aqua: true, zoom: 1.3, yaw:{-0.4 + i * 0.5}}})")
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
        pg.pdf(path=str(salida), width="900mm", height="1200mm", print_background=True, prefer_css_page_size=True)
        nav.close()
