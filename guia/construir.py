# -*- coding: utf-8 -*-
"""Genera la guía de estudio en PDF (A4) con el estilo del cartel."""
import pathlib, re, sys, html as _h
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import texto as G
from cartel import contenido as C

RAIZ = pathlib.Path(__file__).resolve().parents[1]

CSS = """
@font-face { font-family: Mono; src: url(../assets/fuentes/AnonymousPro-Regular.ttf); font-weight: 400; }
@font-face { font-family: Mono; src: url(../assets/fuentes/AnonymousPro-Bold.ttf); font-weight: 700; }
@page { size: A4; margin: 20mm 18mm 18mm; }
:root { --tinta:#042f2e; --acento:#0f766e; --tenue:#4f7a76; --fondo:#effcf9; --linea:rgba(4,47,46,.18); --naranja:#134e4a; }
* { box-sizing: border-box; }
body { margin: 0; font-family: "Crimson Text", Georgia, serif; font-size: 11.6pt; line-height: 1.5;
       color: var(--tinta); hyphens: auto; text-align: justify; }
h1, h2, h3, .et, .cartel, .nota b, table, .cita b { font-family: Mono, monospace; }
h1 { font-size: 16pt; letter-spacing: .02em; margin: 0 0 10mm; padding: 4mm 0 3mm; border-top: 1.2mm solid var(--tinta);
     border-bottom: .3mm solid var(--linea); break-before: page; break-after: avoid; text-align: left; }
h1:first-of-type { break-before: avoid; }
h2 { font-size: 12.5pt; color: var(--acento); margin: 8mm 0 2.5mm; break-after: avoid; text-align: left; }
h3 { font-size: 11pt; margin: 7mm 0 2mm; padding: 1.5mm 3mm; background: var(--fondo);
     border-left: 1.6mm solid var(--acento); break-after: avoid; text-align: left; }
p { margin: 0 0 3.2mm; orphans: 2; widows: 2; }
ul { margin: 0 0 4mm; padding-left: 6mm; }
li { margin-bottom: 1.8mm; }
b { font-weight: 700; }
i { font-style: italic; }

.cartel { display: grid; grid-template-columns: 16mm 1fr; gap: 4mm; align-items: start; margin: 5mm 0;
          border: .35mm solid var(--acento); border-left: 2.4mm solid var(--acento); padding: 3mm 4mm;
          background: #fff; font-size: 9.6pt; line-height: 1.38; break-inside: avoid; text-align: left; }
.cartel .n { background: var(--tinta); color: #fff; font-weight: 700; font-size: 13pt; text-align: center;
             padding: 1.5mm 0; }
.cartel .t { display: block; text-transform: uppercase; letter-spacing: .08em; color: var(--acento);
             font-size: 8.4pt; margin-bottom: 1mm; }
.cartel em { font-style: normal; font-family: Mono, monospace; font-weight: 700; }

.nota { border: .35mm dashed var(--naranja); padding: 3mm 4mm; margin: 5mm 0; background: var(--fondo);
        font-size: 10.4pt; line-height: 1.42; break-inside: avoid; }
.cita { margin: 5mm 0; padding: 3mm 0 3mm 5mm; border-left: 2.4mm solid var(--naranja); font-size: 12.2pt;
        font-style: italic; line-height: 1.4; break-inside: avoid; text-align: left; }

table { width: 100%; border-collapse: collapse; margin: 4mm 0 5mm; font-size: 9.4pt; line-height: 1.34;
        text-align: left; }
th { background: var(--tinta); color: #fff; font-weight: 700; text-align: left; padding: 2mm 2.5mm;
     text-transform: uppercase; letter-spacing: .04em; font-size: 8.6pt; }
td { padding: 2.2mm 2.5mm; border-bottom: .25mm solid var(--linea); vertical-align: top;
     font-family: "Crimson Text", Georgia, serif; font-size: 10.2pt; }
tr:nth-child(even) td { background: var(--fondo); }
tbody tr { break-inside: avoid; }
td:first-child { font-family: Mono, monospace; font-weight: 700; color: var(--acento); font-size: 9pt; width: 22%; }

.portada { height: 247mm; display: flex; flex-direction: column; justify-content: space-between; break-after: page;
           text-align: left; }
.portada .arriba { display: flex; justify-content: space-between; align-items: flex-start; }
.portada .arriba img { height: 15mm; }
.portada .arriba img.miti { height: 24mm; }
.portada h1 { border: 0; font-size: 30pt; line-height: 1.12; margin: 0 0 4mm; padding: 0; break-before: avoid; }
.portada .sub { font-size: 14pt; color: var(--acento); line-height: 1.3; margin-bottom: 10mm; }
.portada .quien { font-family: Mono, monospace; font-size: 10pt; line-height: 1.5; }
.portada .banda { background: var(--tinta); color: #fff; font-family: Mono, monospace; font-size: 8.6pt;
                  letter-spacing: .05em; padding: 3mm 4mm; line-height: 1.4; }
.portada .ref { font-family: Mono, monospace; font-size: 8.6pt; color: var(--tenue); line-height: 1.5; }
.indice { font-family: Mono, monospace; font-size: 10pt; line-height: 1.9; }
.indice span { display: block; border-bottom: .25mm dotted var(--linea); }
ol.refs { font-size: 9.6pt; line-height: 1.38; padding-left: 7mm; }
ol.refs li { margin-bottom: 2.6mm; }
"""


def bloque(clase, dato):
    if clase in ("h1", "h2", "h3"):
        return f"<{clase}>{dato}</{clase}>"
    if clase == "p":
        return f"<p>{dato}</p>"
    if clase == "ul":
        return "<ul>" + "".join(f"<li>{x}</li>" for x in dato) + "</ul>"
    if clase == "cita":
        return f'<div class="cita">{dato}</div>'
    if clase == "nota":
        return f'<div class="nota">{dato}</div>'
    if clase == "cartel":
        n, t, d = dato
        return (f'<div class="cartel"><div class="n">{n}</div>'
                f'<div><span class="t">En el cartel · panel {n} · {t}</span>{d}</div></div>')
    if clase == "tabla":
        cols, filas = dato
        th = "".join(f"<th>{c}</th>" for c in cols)
        tb = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in f) + "</tr>" for f in filas)
        return f"<table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table>"
    raise ValueError(clase)


def html():
    cuerpo = "".join(bloque(c, d) for c, d in G.GUIA)
    indice = "".join(f"<span>{t}</span>" for c, t in G.GUIA if c == "h1") + "<span>11. Referencias</span>"
    refs = "".join(f"<li>{r['texto']}</li>" for r in C.REFERENCIAS)
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><title>{G.TITULO}</title><style>{CSS}</style></head><body>
<div class="portada">
  <div>
    <div class="arriba">
      <img src="../assets/img/logo_utm.png" alt="UTM">
      <img class="miti" src="../assets/img/logo_miti.png" alt="MITI">
    </div>
  </div>
  <div>
    <h1>{G.TITULO}</h1>
    <div class="sub">{G.SUB}</div>
    <div class="quien"><b>{G.AUTORA}</b><br>{G.PIE}</div>
  </div>
  <div class="indice">{indice}</div>
  <div class="banda">{C.BANDA}</div>
  <div class="ref">Cartel: {C.TITULO} {C.SUBTITULO}<br>{C.URL_SITIO.replace("https://", "")}</div>
</div>
{cuerpo}
<h1>11. Referencias</h1>
<p>Las {len(C.REFERENCIAS)} fuentes del cartel, en formato Harvard. Esta guía no cita ninguna otra.</p>
<ol class="refs">{refs}</ol>
</body></html>"""


def main():
    salida = RAIZ / "guia" / "guia-de-estudio.html"
    salida.write_text(html(), encoding="utf-8")
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = (p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox"])
             if pathlib.Path("/usr/bin/google-chrome").exists() else p.chromium.launch(channel="chrome"))
        pg = b.new_page()
        pg.goto((RAIZ / "guia" / "guia-de-estudio.html").as_uri())
        pg.wait_for_timeout(900)
        pg.pdf(path=str(RAIZ / "guia" / "guia-de-estudio.pdf"), format="A4", print_background=True,
               tagged=True, outline=True)
        b.close()
    print("✔ guia-de-estudio.pdf")


if __name__ == "__main__":
    main()
