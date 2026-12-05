"""Plantillas HTML/CSS del cartel (90 × 120 cm) y de la página de referencias.

Estilo: FUI/HUD (interfaz técnica de ciencia ficción) en versión clara: fondo blanco, una sola tipografía
monoespaciada, paneles de línea fina con esquinas de visor y nodos, rejilla técnica tenue,
imágenes tramadas (dithering) y una clave de color única para todas las figuras.
"""
import json
import re
from . import contenido as T
from . import expedientes as X
from .diagramas import icono, diagrama_bucle, COL

FUENTE = "'PosterMono', 'Anonymous Pro', 'Liberation Mono', monospace"


def marcas(txt):
    """[NR:..] no reportado → etiqueta."""
    return re.sub(r"\[NR:([^\]]+)\]", r'<span class="pill nr">\1</span>', txt)


def seccion(num, titulo, cuerpo, clase="", exp=None):
    """Panel numerado. Sin abreviaturas de sección: el número y el título bastan.
    exp: expediente interactivo que abre el título (solo en pantalla)."""
    attr = f' data-exp="{exp}"' if exp else ""
    return (f'<section class="panel {clase}"><h2{attr}><span class="num">{num:02d}</span>'
            f'<span class="tt">{titulo}</span></h2>'
            f'<div class="cuerpo">{cuerpo}</div></section>')


CSS = r"""
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf') format('truetype'); font-weight: 400; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf') format('truetype'); font-weight: 700; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf') format('truetype'); font-style: italic; }
@page { size: 900mm 1200mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --tinta:#042f2e; --acento:#0f766e; --tenue:#4f7a76; --linea:rgba(4,47,46,.26);
        --blue:#14b8a6; --red:#0f766e; --green:#5eead4; --orange:#134e4a; --violet:#2dd4bf; --fondo:#effcf9; }
html, body { background:#cde5e1; font-family: FUENTE; color: var(--tinta); }
body { overflow: hidden; }
#escenario { position: fixed; inset: 0; overflow: hidden; touch-action: none; cursor: grab; }
#escenario.moviendo { cursor: grabbing; }
#escenario.moviendo * { cursor: grabbing !important; }
.cartel { width: 900mm; height: 1200mm; position: absolute; top: 0; left: 0; transform-origin: 0 0; overflow: hidden;
          font-size: 21pt; line-height: 1.32; -webkit-print-color-adjust: exact; print-color-adjust: exact;
          background:
            repeating-linear-gradient(0deg, rgba(4,47,46,.05) 0 0.3mm, transparent 0.3mm 15mm),
            repeating-linear-gradient(90deg, rgba(4,47,46,.05) 0 0.3mm, transparent 0.3mm 15mm), #ffffff; }
b, strong { font-weight: 700; color: var(--tinta); }

/* ---------- cabecera ---------- */
header { position: relative; height: 168mm; margin: 12mm 15.5mm 0; border: 0.5mm solid var(--tinta); background: #fff;
         display: grid; grid-template-columns: 112mm 1fr 96mm; align-items: center; padding: 10mm 6mm 40mm; }
header .barra-sup { position: absolute; left: 0; right: 0; top: 0; height: 11mm; background: var(--tinta); color: #fff;
                    display: flex; justify-content: space-between; align-items: center; padding: 0 6mm; font-size: 15pt; letter-spacing: .2em; }
.titulo { text-align: center; }
h1 { font-size: 70pt; line-height: 1.04; font-weight: 700; color: var(--tinta); letter-spacing: -0.045em; white-space: nowrap; }
h1 .sub { display: block; font-size: 40pt; font-weight: 400; color: var(--acento); margin-top: 3mm; letter-spacing: -0.02em; }
.autores { margin-top: 6mm; font-size: 30pt; font-weight: 700; }
.adscr { margin-top: 1.5mm; font-size: 19pt; color: var(--tenue); line-height: 1.35; }
.logo { display: flex; align-items: center; justify-content: center; }
.logo img { max-width: 100%; max-height: 100%; display: block; }
.logo.utm { width: 106mm; height: 44mm; }
.logo.miti { width: 90mm; height: 90mm; justify-self: end; }
.banda-cal { position: absolute; left: 0; right: 0; bottom: 14mm; height: 20mm; background: var(--tinta); color: #fff;
         display: flex; align-items: center; justify-content: center; text-align: center; padding: 0 8mm;
         font-size: 19.5pt; font-weight: 700; letter-spacing: .05em; line-height: 1.15; }
.clave { position: absolute; left: 0; right: 0; bottom: 0; height: 14mm; border-top: 0.4mm solid var(--linea); display: flex;
         align-items: center; justify-content: center; gap: 7mm; font-size: 17pt; letter-spacing: .04em; }
.clave b { letter-spacing: .2em; color: var(--tenue); font-weight: 700; }
.clave span { display: inline-flex; align-items: center; gap: 2.4mm; }
.clave span::before { content: ""; width: 7mm; height: 7mm; background: var(--c); }

/* ---------- paneles tipo visor (versión clara) ---------- */
main { display: grid; grid-template-columns: 285mm 292mm 262mm; column-gap: 15mm; padding: 10mm 15.5mm 0; height: 984mm; }
.col { display: flex; flex-direction: column; gap: 9mm; min-height: 0; position: relative; }
.panel { position: relative; background: #fff; border: 0.4mm solid var(--linea); display: flex; flex-direction: column; min-height: 0;
         background-image:
           linear-gradient(var(--tinta),var(--tinta)), linear-gradient(var(--tinta),var(--tinta)),
           linear-gradient(var(--tinta),var(--tinta)), linear-gradient(var(--tinta),var(--tinta)),
           linear-gradient(var(--tinta),var(--tinta)), linear-gradient(var(--tinta),var(--tinta)),
           linear-gradient(var(--tinta),var(--tinta)), linear-gradient(var(--tinta),var(--tinta));
         background-repeat: no-repeat;
         background-size: 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm;
         background-position: left top, left top, right top, right top, left bottom, left bottom, right bottom, right bottom; }
.panel::before { content: ""; position: absolute; width: 2.4mm; height: 2.4mm; border-radius: 50%; background: var(--tinta); top: -1.4mm; right: 22%; }
.panel { flex: 1 1 auto; }           /* todos reparten el espacio sobrante */
.panel.crece { flex-grow: 3; }      /* los paneles con imagen o diagrama se llevan más */
.panel h2 { display: flex; align-items: stretch; border-bottom: 0.5mm solid var(--tinta); }
.panel h2 .num { background: var(--tinta); color: #fff; font-size: 34pt; font-weight: 700; padding: 1.5mm 4mm; display: flex; align-items: center; }
.panel h2 .tt { font-size: 31pt; font-weight: 700; text-transform: uppercase; letter-spacing: .04em; padding: 2.6mm 4mm 2.2mm; line-height: 1.1; align-self: center; }
.panel .cuerpo { padding: 4mm 5mm 4.5mm; flex: 1; display: flex; flex-direction: column; justify-content: space-between; min-height: 0; }
.cuerpo > * + * { margin-top: 3mm; }
.lista { list-style: none; }
.lista li { position: relative; padding-left: 7mm; }
.lista li + li { margin-top: 2.4mm; }
.lista li::before { content: "▸"; position: absolute; left: 0; color: var(--acento); }
.pie { font-size: 17.5pt; line-height: 1.3; color: var(--tenue); }
.pie b { color: var(--tinta); }
.cita { color: var(--acento); }

.resumen p { font-size: 24pt; line-height: 1.34; }
.conceptos { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm; }
.conceptos div { border: 0.4mm solid var(--linea); border-left: 1.6mm solid var(--tinta); padding: 2.2mm 3mm; font-size: 20pt; line-height: 1.22; }
.conceptos b { display: block; text-transform: uppercase; letter-spacing: .05em; font-size: 17.5pt; color: var(--acento); }
.fotos { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; flex: 1 1 152mm; min-height: 130mm; }
.fotos figure { position: relative; border: 0.4mm solid var(--tinta); display: flex; flex-direction: column; min-height: 0; }
.fotos .img { flex: 1; min-height: 0; background-size: cover; background-position: center; image-rendering: pixelated; }
.fotos b { position: absolute; left: 0; top: 0; background: var(--tinta); color: #fff; font-size: 16pt; padding: 0 2mm; }
.fotos figcaption { font-size: 16pt; line-height: 1.15; padding: 1mm 1.6mm; border-top: 0.4mm solid var(--tinta); }
.ods { font-size: 17.5pt; line-height: 1.28; border: 0.4mm dashed var(--linea); padding: 2mm 3mm; }

.pregunta { border: 0.6mm solid var(--acento); border-left: 3.4mm solid var(--acento); background: var(--fondo);
            padding: 4mm 5mm; font-size: 24.5pt; line-height: 1.28; }
.pregunta b.et { display: block; font-size: 15pt; letter-spacing: .2em; color: var(--acento); text-transform: uppercase; margin-bottom: 1mm; }
.noafirma { font-size: 19pt; line-height: 1.28; border: 0.4mm dashed var(--orange); padding: 2mm 3mm; color: var(--tinta); }

.hipo { display: grid; grid-template-columns: 50mm 1fr; gap: 2.6mm 4mm; font-size: 21pt; line-height: 1.26; }
.hipo dt { font-weight: 700; color: #fff; background: var(--acento); padding: 1.2mm 2mm; align-self: start; text-align: center; font-size: 16pt; letter-spacing: .04em; }
.destacado { border-left: 2.4mm solid var(--orange); background: var(--fondo); padding: 2.8mm 3.6mm; font-size: 20pt; line-height: 1.28; }
.brazos { display: grid; grid-template-columns: 12mm 1fr; gap: 2.4mm 3.4mm; font-size: 19.5pt; line-height: 1.24; }
.brazos dt { font-weight: 700; background: var(--tinta); color: #fff; text-align: center; align-self: start; }
.brazos dt.clave-e { background: var(--orange); }
.espec { display: grid; grid-template-columns: 58mm 1fr; font-size: 19.5pt; line-height: 1.24; }
.espec dt, .espec dd { padding: 2mm 0; border-top: 0.35mm solid var(--linea); }
.espec dt { font-weight: 700; color: var(--acento); text-transform: uppercase; font-size: 15.5pt; letter-spacing: .03em; }
.sup { display: grid; grid-template-columns: 1fr 1fr; gap: 2mm; }
.sup div { border: 0.4mm solid var(--linea); border-top: 1.6mm solid var(--orange); padding: 2.2mm 3mm; font-size: 17.5pt; line-height: 1.2; }
.sup b { display: block; text-transform: uppercase; letter-spacing: .04em; font-size: 15.5pt; color: var(--orange); }
.limites { list-style: none; }
.limites li { position: relative; padding-left: 9mm; font-size: 20pt; line-height: 1.26; }
.limites li + li { margin-top: 2mm; }
.limites li::before { content: "!"; position: absolute; left: 0; top: 0; width: 5.6mm; height: 5.6mm; background: var(--orange);
                      color: #fff; font-weight: 700; font-size: 13pt; display: flex; align-items: center; justify-content: center; }
.alerta { border: 0.6mm solid var(--orange); border-left: 3.4mm solid var(--orange); background: #fff;
          padding: 3mm 4mm; font-size: 19.5pt; line-height: 1.28; }
.final { border: 0.6mm solid var(--tinta); background: var(--fondo); padding: 4mm 5mm; font-size: 23pt; line-height: 1.3; }
.fracaso { font-size: 17pt; line-height: 1.24; }

.qpc { display: grid; grid-template-columns: 37mm 1fr; gap: 2mm 3.5mm; font-size: 20.5pt; line-height: 1.25; }
.qpc dt { font-weight: 700; color: #fff; background: var(--acento); padding: 0.5mm 2mm; align-self: start; text-align: center; }
.hip { border: 0.6mm solid var(--orange); border-left: 3mm solid var(--orange); background: var(--fondo); padding: 3mm 4mm; font-size: 21.5pt; line-height: 1.3; }
.hip > b:first-child { display: block; font-size: 16pt; letter-spacing: .2em; color: var(--orange); text-transform: uppercase; }
.vars { display: grid; grid-template-columns: 52mm 1fr; font-size: 18pt; line-height: 1.22; }
.vars dt, .vars dd { padding: 1.2mm 0; border-top: 0.35mm solid var(--linea); }
.vars dt { font-weight: 700; color: var(--acento); text-transform: uppercase; font-size: 14.5pt; letter-spacing: .03em; }

table.dec { width: 100%; border-collapse: collapse; font-size: 19pt; line-height: 1.22; }
table.dec th, table.dec td { text-align: left; vertical-align: top; padding: 2.4mm 1.6mm; border-top: 0.35mm solid var(--linea); }
table.dec th { width: 34%; color: var(--orange); text-transform: uppercase; font-size: 14.5pt; letter-spacing: .03em; }
.req { display: flex; flex-wrap: wrap; gap: 1.8mm; align-items: center; font-size: 17pt; margin-top: auto !important; }
.req b { color: var(--orange); }
.req span { border: 0.4mm solid var(--orange); padding: 0.2mm 2.2mm; }

.pilares { display: grid; grid-template-columns: 1fr 1fr; gap: 2.6mm; }
.pilar { border: 0.4mm solid var(--linea); border-left: 1.6mm solid var(--c); padding: 2mm 2.6mm; display: grid; grid-template-columns: 12mm 1fr;
         gap: 0 2.6mm; font-size: 17.5pt; line-height: 1.22; }
.pilar .ic { width: 12mm; height: 12mm; border: 0.45mm solid var(--c); padding: 1.8mm; grid-row: span 2; }
.pilar h3 { font-size: 19.5pt; line-height: 1.12; margin-bottom: 0.6mm; }
svg.bucle { width: 100%; height: auto; display: block; margin: 0 auto; }
svg.bucle text { font-family: FUENTE; }
.b-n { font-size: 9.2px; font-weight: 700; fill: #042f2e; }
.b-num { font-size: 10px; font-weight: 700; fill: #fff; }
.b-s { font-size: 7.6px; fill: #4f7a76; }
.b-w { font-size: 8.6px; font-weight: 700; fill: #fff; }
.b-r { font-size: 7.4px; font-weight: 700; fill: #0f766e; }
.b-o { font-size: 9.4px; font-weight: 700; fill: #134e4a; }
.b-c { font-size: 7.4px; font-weight: 700; fill: #042f2e; }
.terminos { display: grid; grid-template-columns: 1fr 1fr; gap: 1.6mm 4mm; font-size: 15pt; line-height: 1.2; }
.terminos b { display: block; color: var(--acento); text-transform: uppercase; font-size: 13.5pt; letter-spacing: .04em; }

/* ---------- visor 3D ---------- */
.visor { position: relative; flex: 1; min-height: 255mm; border: 0.4mm solid var(--tinta);
         background: radial-gradient(circle at 50% 45%, #ffffff 0%, #effcf9 75%),
                     repeating-linear-gradient(0deg, rgba(4,47,46,.06) 0 0.3mm, transparent 0.3mm 10mm),
                     repeating-linear-gradient(90deg, rgba(4,47,46,.06) 0 0.3mm, transparent 0.3mm 10mm); }
.visor canvas, .visor img.impresion { position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; }
.visor img.impresion { display: none; object-fit: contain; }
.pestanas { display: flex; gap: 2mm; flex-wrap: wrap; align-items: center; }
.pestanas button { font: 700 15pt FUENTE; border: 0.4mm solid var(--tinta); background: #fff; color: var(--tinta); padding: 0.6mm 3.2mm; cursor: pointer; }
.pestanas button.activo { background: var(--tinta); color: #fff; }
.pestanas .ctl { margin-left: auto; display: flex; align-items: center; gap: 2mm; font-size: 13pt; color: var(--tenue); }
.pestanas input[type=range] { width: 36mm; accent-color: #0f766e; }
.ampliar { position: absolute; right: 3mm; top: 3mm; z-index: 2; font: 700 13pt FUENTE; border: 0.4mm solid var(--tinta); background: #fff; color: var(--tinta); padding: 0.6mm 2.4mm; cursor: pointer; }
.titulo-modelo { position: absolute; left: 4mm; top: 3mm; z-index: 2; font-size: 14pt; font-weight: 700; color: var(--acento); letter-spacing: .06em; text-transform: uppercase; }
.leyenda { display: grid; grid-template-columns: 1fr 1fr; gap: 1.6mm 4mm; font-size: 17pt; line-height: 1.2; }
.leyenda span { display: flex; gap: 2.2mm; align-items: center; }
.leyenda span::before { content: ""; flex: none; width: 5mm; height: 5mm; background: var(--c); }
.visor:fullscreen { background: #fff; }

/* ---------- tabla evidencia vs. propuesta ---------- */
table.cmp { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 22pt; line-height: 1.24; }
table.cmp th, table.cmp td { overflow-wrap: anywhere; padding: 8.6mm 1.8mm; vertical-align: top; text-align: left; border-top: 0.35mm solid var(--linea); }
table.cmp thead th { border-top: 0; vertical-align: bottom; padding: 0 1mm 1.6mm; }
table.cmp thead .mini { position: relative; height: 110mm; border: 0.4mm solid var(--linea); cursor: pointer;
                        background: radial-gradient(circle at 50% 45%, #fff, #effcf9); }
table.cmp thead .mini canvas, table.cmp thead .mini img { position: absolute; inset: 0; width: 100%; height: 100%; }
table.cmp thead .mini img { display: none; object-fit: contain; }
table.cmp thead .nom { display: block; margin-top: 1.4mm; font-size: 19pt; text-transform: uppercase; letter-spacing: .04em; }
table.cmp thead .nom small { display: block; font-weight: 400; font-size: 12.5pt; color: var(--tenue); text-transform: none; letter-spacing: 0; }
table.cmp thead tr.banda th { font-size: 12.5pt; letter-spacing: .18em; color: var(--tenue); text-align: center; padding: 0 0 1.2mm; border-bottom: 0.6mm solid var(--tinta); }
table.cmp thead tr.banda th.hy { color: var(--orange); border-bottom-color: var(--orange); }
table.cmp thead tr.banda th:first-child { border-bottom: 0; }
table.cmp tbody th { color: var(--acento); font-weight: 700; text-transform: uppercase; font-size: 17.5pt; letter-spacing: .03em; }
table.cmp td.prop { background: var(--fondo); }
.pill { display: inline-block; font-size: 13pt; font-weight: 700; padding: 0.2mm 2mm; white-space: nowrap; border: 0.35mm solid var(--tenue); color: var(--tenue); }
.infra { display: grid; grid-template-columns: 92mm 1fr; gap: 5mm; align-items: center; font-size: 19pt; line-height: 1.25; border: 0.4mm dashed var(--linea); padding: 2mm; }
.infra .mini { position: relative; height: 128mm; cursor: pointer; }
.infra .mini canvas, .infra .mini img { position: absolute; inset: 0; width: 100%; height: 100%; }
.infra .mini img { display: none; object-fit: contain; }

.diseno { display: grid; grid-template-columns: 38mm 1fr; font-size: 17.5pt; line-height: 1.22; }
.diseno dt, .diseno dd { padding: 1.3mm 0; border-top: 0.35mm solid var(--linea); }
.diseno dt { font-weight: 700; color: var(--acento); text-transform: uppercase; font-size: 13.5pt; letter-spacing: .03em; }

.concl .lista li { font-size: 21pt; }
.concl .lista li::before { color: var(--orange); }
.futuras { font-size: 14.5pt; font-weight: 700; color: var(--tenue); letter-spacing: .14em; text-transform: uppercase; }
.futuras div { display: flex; flex-wrap: wrap; gap: 1.8mm; margin-top: 1.2mm; text-transform: none; letter-spacing: 0; }
.futuras span { font-weight: 400; border: 0.4mm solid var(--tinta); color: var(--tinta); padding: 0.8mm 3mm; font-size: 18pt; }

.biblio { margin-top: auto; display: grid; grid-template-columns: 52mm 1fr; gap: 4mm; align-items: center; border-top: 0.5mm solid var(--tinta); padding-top: 3mm; }
.refs .qr, .biblio .qr { border: 0.5mm solid var(--tinta); padding: 1.5mm; }
.biblio .qr img { width: 100%; display: block; }
.biblio .leer { font-size: 18.5pt; line-height: 1.28; }
.biblio .leer b { display: block; font-size: 20pt; color: var(--acento); letter-spacing: .08em; margin-bottom: 0.8mm; }
.biblio .leer small { display: block; font-size: 12pt; color: var(--tenue); margin-top: 1.2mm; word-break: break-all; }
.nav { position: absolute; left: 15.5mm; right: 15.5mm; bottom: 4mm; display: flex; justify-content: space-between; font-size: 13pt; color: var(--tenue); letter-spacing: .12em; }

/* ---------- barra para presentar (solo pantalla) ---------- */
.barra { position: fixed; z-index: 10; top: 10px; right: 12px; display: flex; gap: 6px; font: 700 13px FUENTE; opacity: .4; transition: opacity .2s; }
.barra:hover { opacity: 1; }
.barra .zoom { min-width: 34px; font-size: 16px; line-height: 1; }
.barra .nivel { background: #042f2e; color: #fff; border: 1px solid #042f2e; padding: 6px 8px; min-width: 58px; text-align: center; }
@media (hover: none) { .barra { opacity: .92; } }
@media (max-width: 760px) { .barra { left: 8px; right: 8px; top: 8px; flex-wrap: wrap; justify-content: flex-end; font-size: 12px; gap: 4px; }
  .barra button, .barra a { padding: 5px 7px; } #b-ancho, #b-completa { display: none; } }
.barra button, .barra a { background: #fff; color: #042f2e; border: 1px solid #042f2e; padding: 6px 10px; cursor: pointer; text-decoration: none; }

@media print {
  html, body { background: #fff; }
  .barra, .ampliar, .pestanas { display: none !important; }
  body { overflow: visible; }
  #escenario { position: static !important; overflow: visible !important; width: 900mm !important; height: 1200mm !important; }
  .cartel { transform: none !important; position: static; }
  .visor canvas, .mini canvas { display: none !important; }
  .visor img.impresion, .mini img { display: block !important; }
  .pulso { display: none; }
}
""".replace("FUENTE", FUENTE)


EXP_MINI = {"propuesta": "modelo3d", "dishbrain": "dishbrain", "brainoware": "brainoware", "neuroplatform": "neuroplatform"}
EXP_FOTOS = {"A": "neuronas", "B": "organoide", "C": "organoide-mea"}
EXP_PILARES = ["tejido", "hdmea", "codificacion", "bucle"]
EXP_ESPEC = {"Biológico": "organoide", "Codificación": "codificacion", "Espigas": "espigas", "Lectura": "lectura", "Datos": "datos"}
EXP_FILAS = {"Interfaz": "hdmea", "Paradigma": "bucle", "Latencia": "nr", "Energía": "nr", "Rol humano": "supervision"}


def _x(k):
    return f' data-exp="{k}"' if k else ""


def _mini(k, alt):
    return (f'<div class="mini" data-modelo="{k}"{_x(EXP_MINI.get(k))}><canvas data-mini="{k}"></canvas>'
            f'<img src="assets/img/modelo_{k}_mini.png" alt="{alt}"></div>')


def cartel_html():
    T_ = T
    clave = '<div class="clave"><b>CLAVE DE COLOR</b>' + "".join(
        f'<span style="--c:{COL[c]}">{t}</span>' for c, t in T_.CLAVE_COLOR) + "</div>"

    # 01 Resumen y pregunta
    resumen = (f"<p>{T_.RESUMEN}</p>"
               f'<div class="pregunta" data-exp="pregunta"><b class="et">Pregunta falsable</b>{T_.PREGUNTA_CAJA}</div>'
               f"<p>{T_.CASO}</p>"
               f'<p class="noafirma">{T_.NO_SE_AFIRMA}</p>')

    # 02 Qué se sabe y qué no
    fotos = "".join(f'<figure{_x(EXP_FOTOS.get(l))}><div class="img" style="background-image:url({src})" role="img" aria-label="{alt}"></div><b>{l}</b>'
                    f'<figcaption>{alt}</figcaption></figure>' for l, src, alt in T_.FOTOS)
    marco = ('<div class="conceptos" data-exp="conceptos">' + "".join(f"<div><b>{a}</b>{d}</div>" for a, d in T_.CONCEPTOS) + "</div>"
             f'<p class="destacado" data-exp="conceptos">{T_.CADENA}</p>'
             f'<div class="fotos">{fotos}</div><p class="pie">{T_.FOTOS_PIE}</p>')

    # 03 Método del bucle
    metodo = ('<div class="pilares">' + "".join(
        f'<div class="pilar" style="--c:{COL[c]}"{_x(EXP_PILARES[i])}><div class="ic">{icono(ic, COL[c])}</div><h3>{t}</h3><div>{d}</div></div>'
        for i, (c, ic, t, d) in enumerate(T_.PILARES)) + "</div>"
        + '<div data-exp="bucle">' + diagrama_bucle() + "</div>"
        + '<p class="pie"><b>Figura 2.</b> El bucle en seis pasos: estímulo predecible si acierta, aleatorio si falla '
          '(Kagan et al., 2022). La lectura no se reentrena; las supervisiones humanas actúan fuera del bucle.</p>')

    # 04 Diseño experimental
    diseno = ("<dl class='hipo' data-exp='hipotesis'>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in T_.HIPOTESIS) + "</dl>"
              f'<p class="destacado">{T_.HIPOTESIS_NOTA}</p>'
              "<dl class='brazos' data-exp='brazos'>" + "".join(
                  f'<dt class="{"clave-e" if k == "E" else ""}">{k}</dt><dd>{d}</dd>' for k, d in T_.BRAZOS) + "</dl>"
              f'<p class="noafirma" data-exp="recuperacion">{T_.RECUPERACION}</p>'
              "<dl class='espec'>" + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in T_.ANALISIS) + "</dl>"
              f'<p class="alerta" data-exp="hipotesis">{T_.POTENCIA}</p>'
              '<div class="sup" data-exp="supervision">' + "".join(f"<div><b>{a}</b>{d}</div>" for a, d in T_.SUPERVISION) + "</div>"
              f'<p class="pie">{T_.SUPERVISION_NOTA}</p>')

    # 05 Componentes y modelo
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    comp = ("<dl class='espec'>" + "".join(f"<dt>{a}</dt><dd{_x(EXP_ESPEC.get(a))}>{b}</dd>" for a, b in T_.ESPEC) + "</dl>"
            f'<div class="pestanas">{pest}<label class="ctl">Explosión <input id="explosion" type="range" min="0" max="100" value="100"></label></div>'
            '<div class="visor" id="visor"><span class="titulo-modelo" id="titulo-modelo"></span>'
            '<button class="ampliar" id="ampliar">⛶ Ver en grande</button>'
            '<button class="exp-abrir" data-abre="modelo3d">▸ Abrir expediente</button>'
            '<canvas id="lienzo" aria-label="Modelo conceptual en 3D"></canvas>'
            '<img class="impresion" src="assets/img/modelo_propuesta.png" alt="Modelo conceptual en 3D de la propuesta"></div>'
            '<div class="leyenda" data-exp="modelo3d">' + "".join(f'<span style="--c:{COL[c]}">{t}</span>' for c, t in T_.MODELO_CAPAS) + "</div>"
            f'<p class="pie">{T_.MODELO_PIE}</p>')

    # 06 Evidencia publicada vs. diseño
    cab = "".join(f'<th>{_mini(k, "Esquema 3D de " + n)}<span class="nom">{n}<small>{c}</small></span></th>' for k, n, c in T_.TABLA_COLS)
    filas = "".join(f"<tr><th{_x(EXP_FILAS.get(a))}>{a}</th><td>{marcas(b)}</td><td>{marcas(c)}</td><td class='prop'>{marcas(d)}</td></tr>"
                    for a, b, c, d in T_.TABLA)
    tabla = ('<table class="cmp"><colgroup><col style="width:19%"><col style="width:26%"><col style="width:26%"><col style="width:29%"></colgroup>'
             '<thead><tr class="banda"><th></th><th colspan="2">EVIDENCIA PUBLICADA</th><th class="hy">SIN DATOS: DISEÑO</th></tr>'
             f'<tr><th></th>{cab}</tr></thead><tbody>{filas}</tbody></table>'
             f'<div class="infra">{_mini("neuroplatform", "Esquema 3D de Neuroplatform")}<p data-exp="neuroplatform">{T_.INFRA}</p></div>'
             '<p class="pie"><b>Figura 4.</b> Las dos primeras columnas son trabajos publicados; la tercera son decisiones '
             'de este cartel, sin resultados. La comparación no implica paridad.</p>')

    # 07 Límites y conclusión
    cierre = (f'<ul class="limites" data-exp="limites">{"".join(f"<li>{x}</li>" for x in T_.LIMITES)}</ul>'
              f'<p class="final" data-exp="futuro">{T_.CONCLUSION}</p>'
              '<div class="futuras" data-exp="futuro">Siguiente paso, en este orden<div>' + "".join(f"<span>{x}</span>" for x in T_.LINEAS_FUTURAS) + "</div></div>"
              '<div class="biblio"><div class="qr"><img src="assets/qr-cartel.svg" alt="Código QR al cartel interactivo"></div>'
              f'<div class="leer"><b>▸ CARTEL INTERACTIVO</b>Expedientes por sección, modelos 3D, protocolo completo y '
              f'{len(T_.REFERENCIAS)} referencias en formato Harvard con DOI.'
              f'<small>{T_.URL_SITIO.replace("https://", "")}</small></div></div>')

    exp_json = json.dumps(X.EXPEDIENTES, ensure_ascii=False).replace("</", "<\\/")

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T_.TITULO} {T_.SUBTITULO}</title>
<style>{CSS}</style>
<link rel="stylesheet" href="assets/expedientes.css">
</head>
<body>
<div class="barra">
  <button id="b-menos" class="zoom" title="Alejar (tecla −)">−</button><span class="nivel" id="nivel">100 %</span><button id="b-mas" class="zoom" title="Acercar (tecla +)">+</button>
  <button id="b-ajustar" title="Cartel completo (tecla 0)">Ajustar</button><button id="b-ancho">A lo ancho</button>
  <button id="b-completa">Pantalla completa</button><button id="b-marcas" title="Mostrar u ocultar las marcas +">Marcas +</button><a href="referencias.html">Bibliografía</a><a href="cartel-90x120.pdf">PDF</a>
</div>
<div id="escenario">
<div class="cartel" id="cartel">
<header>
  <div class="barra-sup"><span>MITI // UTM MORELIA // {T_.MATERIA.split(" · ")[0].upper()}</span><span>CARTEL CIENTÍFICO // 90 × 120 CM</span></div>
  <div class="logo utm"><img src="assets/img/logo_utm.png" alt="Universidad Tecnológica de Morelia"></div>
  <div class="titulo">
    <h1>{T_.TITULO}<span class="sub">{T_.SUBTITULO}</span></h1>
    <p class="autores">{T_.AUTORES}</p>
    <p class="adscr">{T_.ADSCRIPCION}<br>{T_.MATERIA}</p>
  </div>
  <div class="logo miti"><img src="assets/img/logo_miti.png" alt="MITI, generación 2026-2028"></div>
  <div class="banda-cal">{T_.BANDA}</div>
  {clave}
</header>
<main>
  <div class="col">
    {seccion(1, "Resumen y pregunta", resumen, exp="pregunta")}
    {seccion(2, "Qué se sabe y qué no", marco, "crece", exp="conceptos")}
    {seccion(3, "Método del bucle", metodo, "crece", exp="metodo")}
  </div>
  <div class="col">
    {seccion(4, "Diseño experimental", diseno, exp="hipotesis")}
    {seccion(5, "Componentes y modelo", comp, "crece", exp="modelo3d")}
  </div>
  <div class="col">
    {seccion(6, "Evidencia publicada vs. diseño", tabla, "crece", exp="dishbrain")}
    {seccion(7, "Límites y conclusión", cierre, exp="limites")}
  </div>
</main>
<div class="nav"><span>{T_.AUTORES.upper()} // MITI-UTM // 2026</span><span>{T_.URL_SITIO.replace("https://", "")}</span></div>
</div>
</div>
<script src="assets/modelos3d.js"></script>
<script id="exp-datos" type="application/json">{exp_json}</script>
<script src="assets/expedientes.js"></script>
<script>
(function () {{
  const PX = 3.7795275591, W = 900 * PX, H = 1200 * PX;
  const esc = document.getElementById('escenario'), cartel = document.getElementById('cartel');
  // zoom y desplazamiento: rueda del ratón, arrastre, pellizco con dos dedos y teclas + − 0
  let s = 1, tx = 0, ty = 0, modo = 'ajustar';
  const visores = [];
  const ajuste = () => Math.min(innerWidth / W, innerHeight / H);
  const nivel = document.getElementById('nivel');
  function pintar() {{
    const w = W * s, h = H * s, vw = innerWidth, vh = innerHeight;
    tx = w <= vw ? (vw - w) / 2 : Math.min(0, Math.max(vw - w, tx));
    ty = h <= vh ? (vh - h) / 2 : Math.min(0, Math.max(vh - h, ty));
    cartel.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';
    nivel.textContent = Math.round(s / ajuste() * 100) + ' %';
    clearTimeout(pintar.t); pintar.t = setTimeout(() => visores.forEach(v => v.resize()), 160);   // nitidez de los modelos al zoom
  }}
  function zoomEn(f, x, y) {{
    const n = Math.max(ajuste(), Math.min(2.5, s * f));
    tx = x - (x - tx) * n / s; ty = y - (y - ty) * n / s; s = n; modo = 'libre'; pintar();
  }}
  function encuadrar(m) {{
    modo = m;
    if (m === 'ajustar') s = ajuste();
    else if (m === 'ancho') {{ s = innerWidth / W; tx = 0; ty = 0; }}
    pintar();
  }}
  addEventListener('resize', () => modo === 'libre' ? (s = Math.max(s, ajuste()), pintar()) : encuadrar(modo));
  encuadrar('ajustar');
  document.getElementById('b-ajustar').onclick = () => encuadrar('ajustar');
  document.getElementById('b-ancho').onclick = () => encuadrar('ancho');
  document.getElementById('b-mas').onclick = () => zoomEn(1.4, innerWidth / 2, innerHeight / 2);
  document.getElementById('b-menos').onclick = () => zoomEn(1 / 1.4, innerWidth / 2, innerHeight / 2);
  const libre = el => !el.closest('#lienzo, input, button, select, label, a, iframe');
  esc.addEventListener('wheel', e => {{
    if (e.target.closest('#lienzo')) return;            // en el visor 3D la rueda acerca el modelo
    e.preventDefault(); e.stopPropagation();
    zoomEn(Math.exp(-Math.max(-60, Math.min(60, e.deltaY * (e.deltaMode ? 30 : 1))) * 0.004), e.clientX, e.clientY);
  }}, {{ passive: false, capture: true }});
  const dedos = new Map(); let ini = null, movido = false;
  esc.addEventListener('pointerdown', e => {{
    if (e.button > 0 || !libre(e.target)) return;
    dedos.set(e.pointerId, [e.clientX, e.clientY]); movido = false;
    ini = {{ tx, ty, s, p: [...dedos.values()] }};
  }});
  addEventListener('pointermove', e => {{
    if (!dedos.has(e.pointerId) || !ini) return;
    dedos.set(e.pointerId, [e.clientX, e.clientY]);
    const p = [...dedos.values()];
    if (p.length !== ini.p.length) {{ ini = {{ tx, ty, s, p }}; return; }}
    const c = q => [(q[0][0] + (q[1] ? q[1][0] : q[0][0])) / 2, (q[0][1] + (q[1] ? q[1][1] : q[0][1])) / 2];
    const [x0, y0] = c(ini.p), [x1, y1] = c(p);
    if (!movido && Math.hypot(x1 - x0, y1 - y0) < 5 && p.length < 2) return;
    if (!movido) {{ movido = true; esc.classList.add('moviendo'); }}
    let n = ini.s;
    if (p.length >= 2) n = Math.max(ajuste(), Math.min(2.5, ini.s * Math.hypot(p[1][0] - p[0][0], p[1][1] - p[0][1]) /
                                                         Math.max(1, Math.hypot(ini.p[1][0] - ini.p[0][0], ini.p[1][1] - ini.p[0][1]))));
    s = n; tx = x1 - (x0 - ini.tx) * n / ini.s; ty = y1 - (y0 - ini.ty) * n / ini.s; modo = 'libre'; pintar();
  }});
  const soltar = e => {{ if (!dedos.delete(e.pointerId)) return; ini = dedos.size ? {{ tx, ty, s, p: [...dedos.values()] }} : null; if (!dedos.size) esc.classList.remove('moviendo'); }};
  addEventListener('pointerup', soltar); addEventListener('pointercancel', soltar);
  // un arrastre no debe abrir el expediente sobre el que terminó
  addEventListener('click', e => {{ if (movido) {{ e.stopPropagation(); e.preventDefault(); movido = false; }} }}, true);
  // al recorrer expedientes con ← →, llevar a la vista la zona del cartel si quedó fuera
  window.Cartel = {{ mostrar(el) {{
    const r = el.getBoundingClientRect();
    if (r.left >= 0 && r.right <= innerWidth && r.top >= 0 && r.bottom <= innerHeight) return;
    tx += innerWidth / 2 - (r.left + r.width / 2); ty += innerHeight / 2 - (r.top + r.height / 2); pintar();
  }} }};
  addEventListener('keydown', e => {{
    if (e.target.closest('input, textarea') || document.querySelector('#exp-raiz.abierto, #exp-luz.abierto')) return;
    if (e.key === '+' || e.key === '=') zoomEn(1.4, innerWidth / 2, innerHeight / 2);
    else if (e.key === '-') zoomEn(1 / 1.4, innerWidth / 2, innerHeight / 2);
    else if (e.key === '0') encuadrar('ajustar');
  }});
  document.getElementById('b-marcas').onclick = () => document.body.classList.toggle('sin-marcas');
  document.getElementById('b-completa').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();

  const visor = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', {{ mono: true, aqua: true }});
  visores.push(visor);
  const titulo = document.getElementById('titulo-modelo');
  const botones = [...document.querySelectorAll('.pestanas button')];
  function elegir(k) {{ visor.set(k); titulo.textContent = '▸ ' + Modelos3D.MODELS[k].title; botones.forEach(b => b.classList.toggle('activo', b.dataset.modelo === k)); }}
  botones.forEach(b => b.onclick = () => elegir(b.dataset.modelo));
  document.querySelectorAll('.mini').forEach(t => t.onclick = () => elegir(t.dataset.modelo));
  elegir('propuesta');
  const ex = document.getElementById('explosion');
  ex.oninput = () => {{ visor.manualExplode = ex.value / 100; }};
  document.getElementById('ampliar').onclick = () => {{ const v = document.getElementById('visor'); document.fullscreenElement ? document.exitFullscreen() : v.requestFullscreen(); }};
  document.querySelectorAll('canvas[data-mini]').forEach((c, i) => visores.push(new Modelos3D.Viewer(c, c.dataset.mini, {{ labels: false, aqua: true, zoom: 1.25, yaw: -0.4 + i * 0.5 }})));
}})();
</script>
</body>
</html>
"""


def referencias_html():
    T_ = T

    def enlace(r):
        return f'https://doi.org/{r["doi"]}' if "doi" in r else r["url"]
    refs = "".join(f'<li>{r["texto"]} <a href="{enlace(r)}">ABRIR ↗</a></li>' for r in T_.REFERENCIAS)
    proto = "".join('<h3>' + t + '</h3><dl class="proto">'
                    + "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in filas) + "</dl>"
                    for t, filas in T_.PROTOCOLO)
    cred = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in T_.CREDITOS_FIGURAS)
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    # material de los expedientes: videos e imágenes, sin repetir
    vids, imgs = {}, {}
    for d in X.EXPEDIENTES:
        for b in d["bloques"]:
            if b["tipo"] == "video":
                vids.setdefault(b["yt"], b)
            elif b["tipo"] == "fotos":
                for it in b["items"]:
                    imgs.setdefault(it["src"], it)
    lvid = "".join(f'<li>{v["canal"]} · <i>{v["titulo"]}</i> · {v["dur"]} · '
                   f'<a href="https://www.youtube.com/watch?v={v["yt"]}">YOUTUBE ↗</a></li>' for v in vids.values())
    limg = "".join(f'<li>{it["pie"]} {it["credito"]}' + (f' <a href="{it["enlace"]}">FUENTE ↗</a>' if it.get("enlace") else "") + "</li>"
                   for it in imgs.values())
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bibliografía · {T_.TITULO}</title>
<style>
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf'); font-weight: 700; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf'); font-style: italic; }}
body {{ font-family: {FUENTE}; color: #042f2e; margin: 0; background: #fff; line-height: 1.55;
       background-image: repeating-linear-gradient(0deg, rgba(4,47,46,.05) 0 1px, transparent 1px 32px), repeating-linear-gradient(90deg, rgba(4,47,46,.05) 0 1px, transparent 1px 32px); }}
header {{ border-bottom: 2px solid #042f2e; padding: 22px 18px; }}
header small {{ color: #0f766e; letter-spacing: .2em; font-size: .75rem; font-weight: 700; }}
header h1 {{ margin: 6px 0; font-size: 1.35rem; }}
header p {{ margin: 0; font-size: .9rem; color: #4f7a76; }}
main {{ max-width: 860px; margin: 0 auto; padding: 16px; }}
section {{ border: 1px solid rgba(4,47,46,.3); background: #fff; padding: 16px 18px; margin-bottom: 16px; }}
h2 {{ margin: 0 0 10px; font-size: 1.05rem; color: #0f766e; letter-spacing: .12em; text-transform: uppercase; }}
ol li {{ margin-bottom: 12px; }}
a {{ color: #0f766e; font-weight: 700; }}
h3 {{ margin: 18px 0 6px; font-size: .95rem; letter-spacing: .06em; text-transform: uppercase; border-bottom: 1px solid rgba(4,47,46,.25); padding-bottom: 4px; }}
dl.proto {{ display: grid; grid-template-columns: 220px 1fr; gap: 0; font-size: .9rem; }}
dl.proto dt {{ font-weight: 700; color: #0f766e; padding: 7px 10px 7px 0; border-top: 1px solid rgba(4,47,46,.14); }}
dl.proto dd {{ margin: 0; padding: 7px 0; border-top: 1px solid rgba(4,47,46,.14); }}
@media (max-width: 640px) {{ dl.proto {{ grid-template-columns: 1fr; }} dl.proto dd {{ border-top: 0; padding-top: 0; }} }}
table {{ width: 100%; border-collapse: collapse; font-size: .88rem; }} td {{ border-top: 1px solid rgba(4,47,46,.2); padding: 6px 4px; vertical-align: top; }}
.visor {{ position: relative; height: 70vh; max-height: 560px; border: 1px solid #042f2e; background: radial-gradient(circle at 50% 45%, #fff, #effcf9); }}
.visor canvas {{ position: absolute; inset: 0; width: 100%; height: 100%; touch-action: none; }}
.pestanas {{ display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
.pestanas button {{ font: 700 .85rem {FUENTE}; border: 1px solid #042f2e; background: #fff; color: #042f2e; padding: 5px 10px; }}
.pestanas button.activo {{ background: #042f2e; color: #fff; }}
.boton {{ display: inline-block; border: 1px solid #042f2e; color: #042f2e; padding: 9px 14px; text-decoration: none; margin: 4px 6px 0 0; }}
.boton.lleno {{ background: #042f2e; color: #fff; }}
.material li {{ margin-bottom: 6px; font-size: .9rem; }}
.indice {{ display: flex; flex-wrap: wrap; gap: 6px; margin-top: 12px; }}
.indice a {{ font-size: .8rem; border: 1px solid rgba(4,47,46,.4); padding: 4px 8px; text-decoration: none; }}
</style></head><body>
<header><small>MITI // UTM MORELIA // BIBLIOGRAFÍA</small><h1>{T_.TITULO} {T_.SUBTITULO}</h1><p>{T_.AUTORES} · {T_.ADSCRIPCION}<br>{T_.MATERIA}</p>
<a class="boton lleno" href="index.html">◂ CARTEL INTERACTIVO</a><a class="boton" href="cartel-90x120.pdf">PDF 90 × 120 CM</a>
<nav class="indice"><a href="#referencias">Referencias</a><a href="#protocolo">Protocolo</a><a href="#material">Videos e imágenes</a><a href="#modelos">Modelos 3D</a><a href="#creditos">Créditos</a></nav></header>
<main>
<section id="referencias"><h2>▸ Referencias (Harvard)</h2><ol>{refs}</ol></section>
<section id="protocolo"><h2>▸ Protocolo completo</h2><p>Decisiones de diseño, no resultados; los parámetros tomados de trabajos publicados citan su fuente.</p>{proto}</section>
<section id="material" class="material"><h2>▸ Videos de los expedientes</h2><ol>{lvid}</ol><h2>▸ Imágenes de los expedientes</h2><ol>{limg}</ol></section>
<section id="modelos"><h2>▸ Modelos 3D</h2>
<div class="pestanas">{pest}</div><div class="visor"><canvas id="lienzo"></canvas></div></section>
<section id="creditos"><h2>▸ Créditos de las figuras</h2><table>{cred}</table></section>
</main>
<script src="assets/modelos3d.js"></script>
<script>
const v = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', {{ mono: true, aqua: true }});
const bs = [...document.querySelectorAll('.pestanas button')];
bs.forEach(b => b.onclick = () => {{ v.set(b.dataset.modelo); bs.forEach(x => x.classList.toggle('activo', x === b)); }});
</script>
</body></html>
"""
