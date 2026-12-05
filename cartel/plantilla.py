"""Plantillas HTML/CSS del cartel (90 × 120 cm) y de la página de referencias.

Estilo: FUI/HUD (interfaz de ciencia ficción) con acabado de monitor CRT:
fondo casi negro, una sola tipografía monoespaciada, texto en fósforo azul hielo con brillo,
paneles de línea fina con esquinas de visor y nodos, rejilla técnica, líneas de barrido
e imágenes tramadas (dithering).
"""
import re
from . import contenido as T
from .diagramas import icono, diagrama_bucle, COL

FUENTE = "'PosterMono', 'Anonymous Pro', 'Liberation Mono', monospace"


def marcas(txt):
    """[NR:..] no reportado · [AM:..] a medir · [VF:..] verificar · [TBD:..] por definir → etiquetas."""
    clases = {"NR": "nr", "AM": "am", "VF": "vf", "TBD": "tbd"}
    return re.sub(r"\[(NR|AM|VF|TBD):([^\]]+)\]", lambda m: f'<span class="pill {clases[m.group(1)]}">{m.group(2)}</span>', txt)


def seccion(num, titulo, cuerpo, clase="", codigo=""):
    return (f'<section class="panel {clase}"><h2><span class="num">{num:02d}</span><span class="sl">//</span>{titulo}'
            f'<span class="deco">{codigo}<i></i><i></i><i></i><i class="off"></i></span></h2>'
            f'<div class="cuerpo">{cuerpo}</div></section>')


CSS = r"""
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf') format('truetype'); font-weight: 400; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf') format('truetype'); font-weight: 700; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf') format('truetype'); font-style: italic; }
@page { size: 900mm 1200mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --bg:#040a14; --panel:rgba(8,24,44,.72); --fos:#b9e6ff; --cian:#5fd4ff; --tenue:#6f97b8; --linea:rgba(95,212,255,.55);
        --blue:#3d8bff; --red:#ff5a67; --green:#39e58c; --orange:#ffad33; --violet:#b77dff; }
html, body { background:#01040a; font-family: FUENTE; color: var(--fos); }
body { overflow-x: hidden; }
#escenario { position: relative; margin: 0 auto; }
.cartel { width: 900mm; height: 1200mm; position: absolute; top: 0; left: 0; transform-origin: 0 0; overflow: hidden;
          font-size: 24pt; line-height: 1.32; -webkit-print-color-adjust: exact; print-color-adjust: exact;
          background:
            radial-gradient(ellipse at 50% 40%, rgba(40,90,140,.22), transparent 70%),
            repeating-linear-gradient(0deg, rgba(95,212,255,.05) 0 0.35mm, transparent 0.35mm 15mm),
            repeating-linear-gradient(90deg, rgba(95,212,255,.05) 0 0.35mm, transparent 0.35mm 15mm),
            var(--bg); }
/* líneas de barrido CRT y viñeta */
.cartel::after { content: ""; position: absolute; inset: 0; pointer-events: none; z-index: 5;
                 background: repeating-linear-gradient(0deg, rgba(0,0,0,.16) 0 0.5mm, transparent 0.5mm 1.4mm),
                             radial-gradient(ellipse at center, transparent 60%, rgba(0,0,0,.55) 100%); }
.brillo { text-shadow: 0 0 1.2mm rgba(95,212,255,.75), 0 0 4mm rgba(95,212,255,.35); }

/* ---------- cabecera ---------- */
header { position: relative; height: 162mm; margin: 12mm 15.5mm 0; border: 0.5mm solid var(--linea); background: rgba(6,20,38,.75);
         display: grid; grid-template-columns: 112mm 1fr 96mm; align-items: center; padding: 0 6mm; }
header .barra-sup { position: absolute; left: 0; right: 0; top: 0; height: 11mm; border-bottom: 0.4mm solid var(--linea);
                    display: flex; justify-content: space-between; align-items: center; padding: 0 6mm; font-size: 15pt; color: var(--cian); letter-spacing: .2em; }
header .barra-sup b { font-weight: 700; }
.titulo { text-align: center; padding-top: 10mm; }
h1 { font-size: 70pt; line-height: 1.04; font-weight: 700; color: #e6f7ff; letter-spacing: -0.045em; white-space: nowrap;
     text-shadow: 0 0 1.6mm rgba(95,212,255,.9), 0 0 6mm rgba(95,212,255,.45); }
h1 .sub { display: block; font-size: 40pt; font-weight: 400; color: var(--cian); margin-top: 3mm; letter-spacing: -0.02em; }
.autores { margin-top: 6mm; font-size: 30pt; font-weight: 700; color: #fff; }
.adscr { margin-top: 1.5mm; font-size: 19pt; color: var(--fos); line-height: 1.35; }
.dims { margin-top: 4mm; display: flex; justify-content: center; gap: 4mm; font-size: 17pt; color: var(--cian); }
.dims span { border: 0.4mm solid var(--linea); padding: 0.8mm 3.6mm; letter-spacing: .06em; }
.logo { background: #f3f9ff; display: flex; align-items: center; justify-content: center; position: relative; }
.logo img { max-width: 100%; max-height: 100%; display: block; }
.logo.utm { width: 106mm; height: 44mm; padding: 3mm 5mm; }
.logo.miti { width: 88mm; height: 88mm; border-radius: 50%; overflow: hidden; justify-self: end; box-shadow: 0 0 0 0.6mm var(--cian), 0 0 6mm rgba(95,212,255,.5); }

/* ---------- paneles tipo visor ---------- */
main { display: grid; grid-template-columns: 262mm 300mm 262mm; column-gap: 15mm; padding: 12mm 15.5mm 0; height: 996mm; }
.col { display: flex; flex-direction: column; gap: 10mm; min-height: 0; }
.panel { position: relative; background: var(--panel); border: 0.4mm solid rgba(95,212,255,.35); display: flex; flex-direction: column; min-height: 0;
         background-image:
           linear-gradient(var(--cian),var(--cian)), linear-gradient(var(--cian),var(--cian)),
           linear-gradient(var(--cian),var(--cian)), linear-gradient(var(--cian),var(--cian)),
           linear-gradient(var(--cian),var(--cian)), linear-gradient(var(--cian),var(--cian)),
           linear-gradient(var(--cian),var(--cian)), linear-gradient(var(--cian),var(--cian));
         background-repeat: no-repeat;
         background-size: 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm, 9mm 1mm, 1mm 9mm;
         background-position: left top, left top, right top, right top, left bottom, left bottom, right bottom, right bottom; }
.panel::before, .panel::after { content: ""; position: absolute; width: 2.6mm; height: 2.6mm; border-radius: 50%; background: var(--cian);
         box-shadow: 0 0 2mm var(--cian); top: -1.5mm; }
.panel::before { left: 40%; } .panel::after { right: 18%; }
.panel.crece { flex: 1; }
.panel h2 { font-size: 34pt; line-height: 1.1; font-weight: 700; color: #e6f7ff; text-transform: uppercase; letter-spacing: .05em;
            display: flex; align-items: center; gap: 3mm; padding: 3.4mm 5.5mm 3mm; border-bottom: 0.4mm solid var(--linea);
            background: linear-gradient(90deg, rgba(95,212,255,.20), rgba(95,212,255,0) 70%);
            text-shadow: 0 0 1.4mm rgba(95,212,255,.8); }
.panel h2 .num { color: var(--fos); background: rgba(95,212,255,.18); border: 0.4mm solid var(--cian); padding: 0 2mm; font-size: 26pt; }
.panel h2 .sl { color: var(--cian); }
.panel h2 .deco { margin-left: auto; display: flex; gap: 1.2mm; align-items: center; font-size: 12pt; color: var(--tenue); letter-spacing: .1em; text-shadow: none; }
.panel h2 .deco i { width: 2.6mm; height: 5mm; background: var(--cian); opacity: .8; }
.panel h2 .deco i.off { background: transparent; border: 0.35mm solid var(--cian); }
.panel .cuerpo { padding: 4.5mm 5.5mm 5mm; flex: 1; display: flex; flex-direction: column; min-height: 0; }
.cuerpo > * + * { margin-top: 3mm; }
.lista { list-style: none; }
.lista li { position: relative; padding-left: 8mm; }
.lista li + li { margin-top: 2.6mm; }
.lista li::before { content: "▸"; position: absolute; left: 0; color: var(--cian); text-shadow: 0 0 1.5mm var(--cian); }
.abstract p { font-size: 23.5pt; line-height: 1.32; }
b, strong { color: #fff; }

.fotos { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; height: 104mm; }
.fotos figure { position: relative; border: 0.4mm solid var(--linea); display: flex; flex-direction: column; min-height: 0; }
.fotos .img { flex: 1; min-height: 0; background-size: cover; background-position: center; image-rendering: pixelated; }
.fotos b { position: absolute; left: 0; top: 0; background: var(--cian); color: #04101e; font-size: 16pt; padding: 0 2mm; }
.fotos figcaption { font-size: 15pt; line-height: 1.15; padding: 1.2mm 1.6mm; color: var(--fos); border-top: 0.4mm solid var(--linea); background: rgba(4,12,24,.8); }
.pie { font-size: 16pt; line-height: 1.28; color: var(--tenue); }
.pie b { color: var(--cian); }
.hip { border: 0.4mm solid var(--orange); border-left: 2.4mm solid var(--orange); background: rgba(255,173,51,.08); padding: 2.6mm 4mm; font-size: 22pt; }
.hip b { display: block; font-size: 15pt; letter-spacing: .2em; color: var(--orange); text-transform: uppercase; }
.ods { display: flex; flex-wrap: wrap; gap: 2mm; }
.ods span { font-size: 18pt; border: 0.4mm solid var(--linea); padding: 0.6mm 3mm 0.6mm 0; display: inline-flex; align-items: center; gap: 2mm; }
.ods span i { font-style: normal; background: var(--cian); color: #04101e; font-weight: 700; padding: 0 2mm; }
.ods span.cond { border-style: dashed; }
.ods-nota { font-size: 19pt; color: var(--tenue); }

.obj p { font-size: 24pt; }
.qpc { display: grid; grid-template-columns: 38mm 1fr; gap: 2.4mm 4mm; font-size: 22pt; }
.qpc dt { font-weight: 700; color: #04101e; background: var(--violet); padding: 0.6mm 2mm; align-self: start; text-align: center; }

.kw { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; flex: 1; align-content: space-evenly; }
.kw div { text-align: center; font-size: 21pt; line-height: 1.18; }
.kw .ic { width: 28mm; height: 28mm; margin: 0 auto 1.8mm; border: 0.5mm solid var(--orange); padding: 3.6mm; box-shadow: 0 0 3mm rgba(255,173,51,.35) inset; }
.req { display: flex; flex-wrap: wrap; gap: 2mm; align-items: center; font-size: 19pt; }
.req b { color: var(--orange); margin-right: 1mm; }
.req span { border: 0.4mm solid var(--orange); padding: 0.4mm 2.6mm; color: #ffe2b3; }

.pilares { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm; }
.pilar { border: 0.4mm solid var(--linea); border-left: 1.6mm solid var(--c); padding: 2.4mm 3mm; display: grid; grid-template-columns: 14mm 1fr;
         gap: 0 3mm; font-size: 18pt; line-height: 1.2; background: rgba(4,12,24,.55); }
.pilar .ic { width: 14mm; height: 14mm; border: 0.45mm solid var(--c); padding: 2.2mm; grid-row: span 2; }
.pilar h3 { font-size: 19.5pt; line-height: 1.12; margin-bottom: 0.8mm; color: #fff; }
svg.bucle { width: 100%; height: auto; display: block; }
svg.bucle text { font-family: FUENTE; }
.b-n { font-size: 9px; font-weight: 700; fill: #d8f1ff; }
.b-w { font-size: 8px; font-weight: 700; fill: #d8f1ff; }
.b-cen { font-size: 14px; font-weight: 700; fill: #5fd4ff; letter-spacing: .1em; }
.b-no { font-size: 10px; font-weight: 700; fill: #3d8bff; }
.b-si { font-size: 10px; font-weight: 700; fill: #9fdcff; }
.b-o { font-size: 9px; font-weight: 700; fill: #ffad33; }
.b-c { font-size: 7.2px; font-weight: 700; fill: #ffe2b3; }

/* ---------- visor 3D ---------- */
.visor { position: relative; flex: 1; min-height: 0; border: 0.4mm solid var(--linea);
         background: radial-gradient(circle at 50% 45%, rgba(40,110,170,.28), rgba(4,10,20,.2) 70%),
                     repeating-linear-gradient(0deg, rgba(95,212,255,.07) 0 0.3mm, transparent 0.3mm 10mm),
                     repeating-linear-gradient(90deg, rgba(95,212,255,.07) 0 0.3mm, transparent 0.3mm 10mm); }
.visor canvas, .visor img.impresion { position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; }
.visor img.impresion { display: none; object-fit: contain; }
.mira { position: absolute; inset: 4mm; pointer-events: none; border: 0.35mm dashed rgba(95,212,255,.25); }
.pestanas { display: flex; gap: 2mm; flex-wrap: wrap; align-items: center; }
.pestanas button { font: 700 15pt FUENTE; border: 0.4mm solid var(--cian); background: transparent; color: var(--cian); padding: 0.8mm 3.4mm; cursor: pointer; letter-spacing: .05em; }
.pestanas button.activo { background: var(--cian); color: #04101e; }
.pestanas .ctl { margin-left: auto; display: flex; align-items: center; gap: 2mm; font-size: 13pt; color: var(--tenue); }
.pestanas input[type=range] { width: 36mm; accent-color: #5fd4ff; }
.ampliar { position: absolute; right: 3mm; top: 3mm; z-index: 2; font: 700 13pt FUENTE; border: 0.4mm solid var(--cian); background: rgba(4,12,24,.85); color: var(--cian); padding: 0.8mm 2.6mm; cursor: pointer; }
.titulo-modelo { position: absolute; left: 4mm; top: 3mm; z-index: 2; font-size: 14pt; font-weight: 700; color: var(--cian); letter-spacing: .08em; text-transform: uppercase; }
.leyenda { display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm 4mm; font-size: 16pt; line-height: 1.2; }
.leyenda span { display: flex; gap: 2.2mm; align-items: center; }
.leyenda span::before { content: ""; flex: none; width: 5mm; height: 5mm; background: var(--c); box-shadow: 0 0 2mm var(--c); }
.visor:fullscreen { background: #040a14; }

/* ---------- evidencia ---------- */
.evid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; flex: 1; min-height: 0; }
.evid .tarjeta { border: 0.4mm solid var(--linea); cursor: pointer; display: flex; flex-direction: column; min-height: 0; background: rgba(4,12,24,.55); }
.evid .mini { position: relative; flex: 1; min-height: 92mm; }
.evid .mini canvas, .evid .mini img { position: absolute; inset: 0; width: 100%; height: 100%; }
.evid .mini img { display: none; object-fit: contain; }
.evid .txt { padding: 1.8mm 2.4mm 2.2mm; font-size: 16.5pt; line-height: 1.2; border-top: 0.4mm solid var(--linea); }
.evid .txt b { display: block; font-size: 19pt; text-transform: uppercase; color: var(--cian); }
.evid .txt i { font-style: normal; color: var(--tenue); font-size: 13pt; }

/* ---------- tabla tipo ficha ---------- */
table.cmp { width: 100%; border-collapse: collapse; table-layout: fixed; font-size: 19pt; line-height: 1.2; }
table.cmp th, table.cmp td { padding: 2.2mm 1.6mm; vertical-align: top; text-align: left; border-bottom: 0.35mm solid rgba(95,212,255,.25); }
table.cmp thead th { color: #04101e; background: var(--cian); font-size: 18pt; text-transform: uppercase; }
table.cmp thead th.prop { background: var(--orange); }
table.cmp thead th small { display: block; font-weight: 400; font-size: 12pt; text-transform: none; }
table.cmp thead tr.banda th { background: transparent; color: var(--tenue); font-size: 12pt; letter-spacing: .15em; text-align: center; padding: 0.8mm; border-bottom: 0.6mm solid var(--cian); }
table.cmp thead tr.banda th.hy { border-bottom-color: var(--orange); color: var(--orange); }
table.cmp thead tr.banda th:first-child { border-bottom: 0; }
table.cmp tbody th { color: var(--cian); font-weight: 700; text-transform: uppercase; font-size: 15.5pt; letter-spacing: .03em; }
table.cmp td.prop { background: rgba(255,173,51,.08); color: #ffe9c7; }
.pill { display: inline-block; font-size: 15pt; font-weight: 700; padding: 0.2mm 2mm; white-space: nowrap; }
.pill.nr { border: 0.35mm solid var(--tenue); color: var(--tenue); }
.pill.am { border: 0.4mm dashed var(--orange); color: var(--orange); }
.pill.vf { background: #ffd76a; color: #1d1400; }
.pill.tbd { border: 0.35mm solid rgba(185,230,255,.6); color: var(--fos); font-weight: 400; }
.clave { font-size: 14pt; color: var(--tenue); line-height: 1.7; }

.concl .lista li { font-size: 24pt; }
.concl .lista li::before { color: var(--orange); text-shadow: 0 0 1.5mm var(--orange); }
.futuras { font-size: 16pt; font-weight: 700; color: var(--tenue); letter-spacing: .1em; text-transform: uppercase; }
.futuras div { display: flex; flex-wrap: wrap; gap: 2mm; margin-top: 1.4mm; text-transform: none; letter-spacing: 0; }
.futuras span { font-weight: 400; border: 0.4mm solid var(--cian); color: #e6f7ff; padding: 0.6mm 3mm; font-size: 19pt; }

.refs .cuerpo { display: grid; grid-template-columns: 74mm 1fr; gap: 6mm; align-items: center; }
.refs .cuerpo > * + * { margin-top: 0; }
.refs .qr { background: #eef8ff; padding: 3mm; position: relative; box-shadow: 0 0 0 0.6mm var(--cian), 0 0 6mm rgba(95,212,255,.5); }
.refs .qr img { width: 100%; display: block; }
.refs .leer { font-size: 21pt; line-height: 1.3; }
.refs .leer b { display: block; font-size: 24pt; color: var(--cian); letter-spacing: .08em; margin-bottom: 1.5mm; text-shadow: 0 0 1.4mm rgba(95,212,255,.8); }
.refs .leer small { display: block; font-size: 13pt; color: var(--tenue); margin-top: 2mm; word-break: break-all; }
.nav { position: absolute; left: 15.5mm; right: 15.5mm; bottom: 4mm; display: flex; justify-content: space-between; font-size: 13pt; color: var(--tenue); letter-spacing: .12em; z-index: 6; }

/* ---------- barra para presentar (solo pantalla) ---------- */
.barra { position: fixed; z-index: 10; top: 10px; right: 12px; display: flex; gap: 6px; font: 700 13px FUENTE; opacity: .35; transition: opacity .2s; }
.barra:hover { opacity: 1; }
.barra button, .barra a { background: rgba(4,12,24,.9); color: #5fd4ff; border: 1px solid #5fd4ff; padding: 6px 10px; cursor: pointer; text-decoration: none; }

@media print {
  html, body { background: #040a14; }
  .barra, .ampliar, .pestanas { display: none !important; }
  #escenario { width: 900mm !important; height: 1200mm !important; }
  .cartel { transform: none !important; position: static; }
  .visor canvas, .evid .mini canvas { display: none !important; }
  .visor img.impresion, .evid .mini img { display: block !important; }
}
""".replace("FUENTE", FUENTE)


def cartel_html():
    T_ = T
    fotos = "".join(f'<figure><div class="img" style="background-image:url({src})" role="img" aria-label="{alt}"></div><b>{l}</b>'
                    f'<figcaption>{alt}</figcaption></figure>' for l, src, alt in T_.FOTOS)
    intro = (f'<ul class="lista">{"".join(f"<li>{x}</li>" for x in T_.INTRO)}</ul>'
             f'<div class="fotos">{fotos}</div><p class="pie">{T_.FOTOS_PIE}</p>'
             f'<div class="hip"><b>Hypothesis</b>{T_.HIPOTESIS}</div>'
             f'<p class="ods-nota">{T_.ODS_NOTA}</p><div class="ods">'
             + "".join(f'<span class="{"cond" if c else ""}"><i>{n}</i>SDG {n} · {t}</span>' for n, t, c in T_.ODS) + "</div>")
    objetivo = (f"<p>{T_.OBJETIVO}</p><dl class='qpc'>"
                + "".join(f"<dt>{q}</dt><dd>{r}</dd>" for q, r in T_.OBJETIVO_QPC) + "</dl>")
    trabajador = ('<div class="kw">' + "".join(f'<div><div class="ic">{icono(i, COL["orange"])}</div>{t}</div>' for i, t in T_.TRABAJADOR)
                  + '</div><div class="req"><b>Requiere:</b>' + "".join(f"<span>{r}</span>" for r in T_.TRABAJADOR_REQ) + "</div>")
    pilares = ('<div class="pilares">' + "".join(
        f'<div class="pilar" style="--c:{COL[c]}"><div class="ic">{icono(ic, COL[c])}</div><h3>{n + 1}. {t}</h3><div>{d}</div></div>'
        for n, (c, ic, t, d) in enumerate(T_.PILARES)) + "</div>"
        + diagrama_bucle() + '<p class="pie"><b>Figura 2.</b> Diagrama de flujo del procesamiento en bucle cerrado, '
          'con la supervisión del investigador (valida, descarta el cultivo o redefine el protocolo).</p>')
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    modelo = (f'<div class="pestanas">{pest}<label class="ctl">Explosión <input id="explosion" type="range" min="0" max="100" value="100"></label></div>'
              '<div class="visor" id="visor"><div class="mira"></div><span class="titulo-modelo" id="titulo-modelo"></span>'
              '<button class="ampliar" id="ampliar">⛶ Ver en grande</button>'
              '<canvas id="lienzo" aria-label="Modelo 3D interactivo"></canvas>'
              '<img class="impresion" src="assets/img/modelo_propuesta.png" alt="Modelo 3D conceptual de la propuesta"></div>'
              '<div class="leyenda">' + "".join(f'<span style="--c:{COL[c]}">{t}</span>' for c, t in T_.MODELO_CAPAS)
              + f'<span style="--c:{COL["blue"]}">Azul = estímulo · rojo = registro</span></div>'
              '<p class="pie"><b>Figura 3.</b> Modelo conceptual en vista isométrica explosionada (no a escala). '
              'Gira solo; arrástralo para moverlo o escanea el QR para verlo en tu celular.</p>')
    evid = ('<div class="evid">' + "".join(
        f'<div class="tarjeta" data-modelo="{k}"><div class="mini"><canvas data-mini="{k}"></canvas>'
        f'<img src="assets/img/modelo_{k}_mini.png" alt="Modelo 3D de {n}"></div>'
        f'<div class="txt"><b>{n}</b><i>{c}</i><br>{d}</div></div>' for k, n, c, d in T_.EVIDENCIA)
        + '</div><p class="pie"><b>Figura 4.</b> Modelos 3D de los sistemas publicados (elaboración propia; Brainoware es un esquema).</p>')
    filas = "".join(f"<tr><th>{a}</th><td>{marcas(b)}</td><td>{marcas(c)}</td><td class='prop'>{marcas(d)}</td></tr>"
                    for a, b, c, d in T_.TABLA)
    tabla = ('<table class="cmp"><colgroup><col style="width:23%"><col style="width:25%"><col style="width:25%"><col style="width:27%"></colgroup>'
             '<thead><tr class="banda"><th></th><th colspan="2">Evidencia publicada</th><th class="hy">Hipótesis</th></tr>'
             '<tr><th>Criterio</th><th>DishBrain<small>Kagan et al., 2022</small></th><th>Brainoware<small>Cai et al., 2023</small></th>'
             f'<th class="prop">Propuesta</th></tr></thead><tbody>{filas}</tbody></table>'
             f'<p class="clave">{marcas("[NR:No reportado]")} no aparece en el trabajo · {marcas("[AM:A medir]")} pendiente en la propuesta · '
             f'{marcas("[VF:Verificar]")} confirmar en el artículo</p>')
    concl = (f'<ul class="lista">{"".join(f"<li>{x}</li>" for x in T_.CONCLUSIONES)}</ul>'
             '<div class="futuras">Líneas futuras<div>' + "".join(f"<span>{x}</span>" for x in T_.LINEAS_FUTURAS) + "</div></div>")
    refs = ('<div class="qr"><img src="assets/qr-referencias.svg" alt="Código QR a la bibliografía"></div>'
            '<div class="leer"><b>▸ ESCANEA</b>Bibliografía completa en formato Harvard con DOI, créditos de las figuras '
            f'y los modelos 3D para girarlos en tu celular.<small>{T_.URL_REFERENCIAS.replace("https://", "")}</small></div>')

    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{T_.TITULO} {T_.SUBTITULO}</title>
<style>{CSS}</style>
</head>
<body>
<div class="barra">
  <button id="b-ajustar">Ajustar a pantalla</button><button id="b-ancho">Ajustar a lo ancho</button>
  <button id="b-completa">Pantalla completa</button><a href="referencias.html">Referencias</a><a href="cartel-90x120.pdf">PDF</a>
</div>
<div id="escenario">
<div class="cartel" id="cartel">
<header>
  <div class="barra-sup"><span><b>MITI</b> // UTM MORELIA // {T_.MATERIA.split(" · ")[0].upper()}</span><span>CARTEL CIENTÍFICO // 90 × 120 CM</span></div>
  <div class="logo utm"><img src="assets/img/logo_utm.png" alt="Universidad Tecnológica de Morelia"></div>
  <div class="titulo">
    <h1>{T_.TITULO}<span class="sub">{T_.SUBTITULO}</span></h1>
    <p class="autores brillo">{T_.AUTORES}</p>
    <p class="adscr">{T_.ADSCRIPCION}<br>{T_.MATERIA}</p>
    <div class="dims"><span>01 PROCESO</span><span>02 TECNOLOGÍA</span><span>03 TRABAJADOR DEL CONOCIMIENTO</span></div>
  </div>
  <div class="logo miti"><img src="assets/img/logo_miti.png" alt="MITI, generación 2026-2028"></div>
</header>
<main>
  <div class="col">
    {seccion(1, "Abstract", f"<p>{T_.ABSTRACT}</p>", "abstract", "EN")}
    {seccion(2, "Introduction", intro, "", "EN")}
    {seccion(3, "Objetivo general", objetivo, "obj", "QPC")}
    {seccion(4, "Trabajador del conocimiento", trabajador, "crece", "HUM")}
  </div>
  <div class="col">
    {seccion(5, "Metodología", pilares, "", "4P")}
    {seccion(6, "Modelo 3D central", modelo, "crece", "3D")}
  </div>
  <div class="col">
    {seccion(7, "Evidencia publicada", evid, "crece", "LIT")}
    {seccion(8, "Tabla comparativa", tabla, "", "CMP")}
    {seccion(9, "Conclusiones", concl, "concl", "FIN")}
    {seccion(10, "Referencias", refs, "refs", "QR")}
  </div>
</main>
<div class="nav"><span>ORDEN DE LECTURA ▸ ARRIBA → ABAJO · IZQUIERDA → DERECHA (01 → 10)</span><span>{T_.AUTORES.upper()} // 2026</span></div>
</div>
</div>
<script src="assets/modelos3d.js"></script>
<script>
(function () {{
  const PX = 3.7795275591, W = 900 * PX, H = 1200 * PX;
  const esc = document.getElementById('escenario'), cartel = document.getElementById('cartel');
  let modo = 'ajustar';
  function escalar() {{
    if (matchMedia('print').matches) return;
    const s = modo === 'ajustar' ? Math.min(innerWidth / W, innerHeight / H) : innerWidth / W;
    cartel.style.transform = 'scale(' + s + ')';
    esc.style.width = (W * s) + 'px'; esc.style.height = (H * s) + 'px';
  }}
  addEventListener('resize', escalar); escalar();
  document.getElementById('b-ajustar').onclick = () => {{ modo = 'ajustar'; escalar(); }};
  document.getElementById('b-ancho').onclick = () => {{ modo = 'ancho'; escalar(); }};
  document.getElementById('b-completa').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();

  const visor = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', {{ hud: true }});
  const titulo = document.getElementById('titulo-modelo');
  const botones = [...document.querySelectorAll('.pestanas button')];
  function elegir(k) {{ visor.set(k); titulo.textContent = '▸ ' + Modelos3D.MODELS[k].title; botones.forEach(b => b.classList.toggle('activo', b.dataset.modelo === k)); }}
  botones.forEach(b => b.onclick = () => elegir(b.dataset.modelo));
  document.querySelectorAll('.tarjeta').forEach(t => t.onclick = () => elegir(t.dataset.modelo));
  elegir('propuesta');
  const ex = document.getElementById('explosion');
  ex.oninput = () => {{ visor.manualExplode = ex.value / 100; }};
  document.getElementById('ampliar').onclick = () => {{ const v = document.getElementById('visor'); document.fullscreenElement ? document.exitFullscreen() : v.requestFullscreen(); }};
  document.querySelectorAll('canvas[data-mini]').forEach((c, i) => new Modelos3D.Viewer(c, c.dataset.mini, {{ hud: true, labels: false, zoom: 1.3, yaw: -0.4 + i * 0.5 }}));
}})();
</script>
</body>
</html>
"""


def referencias_html():
    T_ = T
    refs = "".join(f'<li>{r["texto"]} <a href="https://doi.org/{r["doi"]}">ABRIR ARTÍCULO ↗</a></li>' for r in T_.REFERENCIAS)
    cred = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in T_.CREDITOS_FIGURAS)
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Referencias · {T_.TITULO}</title>
<style>
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf'); font-weight: 700; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf'); font-style: italic; }}
body {{ font-family: {FUENTE}; color: #b9e6ff; margin: 0; background: #040a14; line-height: 1.55;
       background-image: repeating-linear-gradient(0deg, rgba(95,212,255,.05) 0 1px, transparent 1px 32px), repeating-linear-gradient(90deg, rgba(95,212,255,.05) 0 1px, transparent 1px 32px); }}
header {{ border-bottom: 1px solid #5fd4ff; padding: 22px 18px; background: rgba(6,20,38,.85); }}
header small {{ color: #5fd4ff; letter-spacing: .2em; font-size: .75rem; }}
header h1 {{ margin: 6px 0; font-size: 1.35rem; color: #e6f7ff; text-shadow: 0 0 6px rgba(95,212,255,.7); }}
header p {{ margin: 0; font-size: .9rem; }}
main {{ max-width: 860px; margin: 0 auto; padding: 16px; }}
section {{ border: 1px solid rgba(95,212,255,.45); background: rgba(8,24,44,.75); padding: 16px 18px; margin-bottom: 16px; }}
h2 {{ margin: 0 0 10px; font-size: 1.05rem; color: #5fd4ff; letter-spacing: .12em; text-transform: uppercase; }}
ol li {{ margin-bottom: 12px; }}
a {{ color: #5fd4ff; font-weight: 700; }}
i {{ color: #e6f7ff; }}
table {{ width: 100%; border-collapse: collapse; font-size: .88rem; }} td {{ border-top: 1px solid rgba(95,212,255,.25); padding: 6px 4px; vertical-align: top; }}
.visor {{ position: relative; height: 70vh; max-height: 560px; border: 1px solid rgba(95,212,255,.45); background: radial-gradient(circle at 50% 45%, rgba(40,110,170,.3), transparent 70%); }}
.visor canvas {{ position: absolute; inset: 0; width: 100%; height: 100%; touch-action: none; }}
.pestanas {{ display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
.pestanas button {{ font: 700 .85rem {FUENTE}; border: 1px solid #5fd4ff; background: transparent; color: #5fd4ff; padding: 5px 10px; }}
.pestanas button.activo {{ background: #5fd4ff; color: #04101e; }}
.boton {{ display: inline-block; border: 1px solid #5fd4ff; color: #5fd4ff; padding: 9px 14px; text-decoration: none; margin: 4px 6px 0 0; }}
</style></head><body>
<header><small>MITI // UTM MORELIA // BIBLIOGRAFÍA</small><h1>{T_.TITULO} {T_.SUBTITULO}</h1><p>{T_.AUTORES} · {T_.ADSCRIPCION}<br>{T_.MATERIA}</p></header>
<main>
<section><h2>▸ Referencias (Harvard)</h2><ol>{refs}</ol></section>
<section><h2>▸ Modelos 3D interactivos</h2><p>Arrastra para girar, pellizca o usa la rueda para acercar; doble toque para restablecer.</p>
<div class="pestanas">{pest}</div><div class="visor"><canvas id="lienzo"></canvas></div></section>
<section><h2>▸ Créditos de las figuras</h2><table>{cred}</table></section>
<section><h2>▸ Cartel completo</h2><a class="boton" href="index.html">VER CARTEL INTERACTIVO</a><a class="boton" href="cartel-90x120.pdf">DESCARGAR PDF 90 × 120 CM</a></section>
</main>
<script src="assets/modelos3d.js"></script>
<script>
const v = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', {{ hud: true }});
const bs = [...document.querySelectorAll('.pestanas button')];
bs.forEach(b => b.onclick = () => {{ v.set(b.dataset.modelo); bs.forEach(x => x.classList.toggle('activo', x === b)); }});
</script>
</body></html>
"""
