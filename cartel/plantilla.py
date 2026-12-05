"""Plantillas HTML/CSS del cartel (90 × 120 cm) y de la página de referencias."""
import re
from . import contenido as T
from .diagramas import icono, patron_neuronal, diagrama_bucle, COL

FUENTE = "Arial, 'Liberation Sans', Helvetica, sans-serif"  # una sola tipografía sans serif común


def marcas(txt):
    """[NR:..] no reportado · [AM:..] a medir · [VF:..] verificar · [TBD:..] por definir → etiquetas."""
    clases = {"NR": "nr", "AM": "am", "VF": "vf", "TBD": "tbd"}
    return re.sub(r"\[(NR|AM|VF|TBD):([^\]]+)\]", lambda m: f'<span class="pill {clases[m.group(1)]}">{m.group(2)}</span>', txt)


def seccion(num, titulo, cuerpo, clase=""):
    return (f'<section class="caja {clase}"><h2><span class="num">{num}</span>{titulo}</h2>'
            f'<div class="cuerpo">{cuerpo}</div></section>')


CSS = r"""
@page { size: 900mm 1200mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --ink:#14213d; --navy:#13224a; --indigo:#2d2a7a; --violet:#8b46c9; --blue:#1f63d6; --red:#d63a3a;
        --green:#1f9d5a; --orange:#ef8a17; --muted:#5a6680; --line:#cdd5e4; --bg:#e8ecf4; }
html, body { background:#2a3047; font-family: FUENTE; color: var(--ink); }
body { overflow-x: hidden; }
#escenario { position: relative; margin: 0 auto; }
.cartel { width: 900mm; height: 1200mm; background: var(--bg); position: absolute; top: 0; left: 0; transform-origin: 0 0;
          overflow: hidden; font-size: 24pt; line-height: 1.3; box-shadow: 0 10px 60px rgba(0,0,0,.45);
          -webkit-print-color-adjust: exact; print-color-adjust: exact; }

/* ---------- cabecera ---------- */
header { position: relative; height: 174mm; color: #fff; text-align: center; overflow: hidden;
         background: linear-gradient(120deg, #0f1c3f 0%, #1d2a64 55%, #3a2378 100%); padding: 22mm 40mm 0; }
header .patron { position: absolute; inset: 0; width: 100%; height: 100%; }
header > h1, header > p, header > .dims { position: relative; }
h1 { font-size: 96pt; line-height: 1.05; font-weight: 700; letter-spacing: -0.01em; }
h1 .sub { display: block; font-size: 60pt; font-weight: 400; color: #dbe3ff; margin-top: 3mm; }
.autores { margin-top: 7mm; font-size: 36pt; font-weight: 700; }
.adscr { margin-top: 2mm; font-size: 24pt; color: #cfd8f5; }
.dims { margin-top: 4mm; display: inline-flex; gap: 6mm; font-size: 20pt; color: #dbe3ff; }
.dims span { border: 0.5mm solid rgba(255,255,255,.45); border-radius: 10mm; padding: 1.2mm 5mm; }
.emblema { position: absolute; top: 24mm; width: 120mm; height: 120mm; }
.emblema.izq { left: 6mm; } .emblema.der { right: 6mm; }
.logo { position: absolute; background: #fff; display: flex; align-items: center; justify-content: center; box-shadow: 0 1mm 4mm rgba(0,0,0,.35); }
.logo img { max-width: 100%; max-height: 100%; display: block; }
.logo.izq { left: 18mm; top: 104mm; width: 128mm; height: 54mm; border-radius: 4mm; padding: 4mm 6mm; }
.logo.der { right: 26mm; top: 92mm; width: 76mm; height: 76mm; border-radius: 50%; padding: 0; overflow: hidden; }

/* ---------- rejilla ---------- */
main { display: grid; grid-template-columns: 262mm 300mm 262mm; column-gap: 15mm; padding: 12mm 15.5mm 0; height: 992mm; }
.col { display: flex; flex-direction: column; gap: 11mm; min-height: 0; }
.col > .caja.crece { flex: 1; }
.caja { background: #fff; border-radius: 5mm; border: 0.5mm solid var(--line); overflow: hidden; box-shadow: 0 1mm 2.5mm rgba(20,33,61,.08); display: flex; flex-direction: column; }
.caja h2 { font-size: 40pt; line-height: 1.1; font-weight: 700; color: #fff; padding: 3.6mm 6mm; display: flex; align-items: center; gap: 4mm;
           background: linear-gradient(90deg, var(--navy), var(--indigo)); }
.caja h2 .num { flex: none; width: 14mm; height: 14mm; border-radius: 50%; background: var(--violet); display: inline-flex;
                align-items: center; justify-content: center; font-size: 26pt; }
.caja .cuerpo { padding: 5mm 6.5mm 6mm; flex: 1; display: flex; flex-direction: column; }
p + p { margin-top: 3mm; }
.lista { list-style: none; }
.lista li { position: relative; padding-left: 8mm; }
.lista li + li { margin-top: 3mm; }
.lista li::before { content: ""; position: absolute; left: 0.5mm; top: 0.48em; width: 3.6mm; height: 3.6mm; border-radius: 50%; background: var(--violet); }
.abstract p { font-size: 22.5pt; line-height: 1.32; }

.fotos { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; margin-top: 5mm; }
.fotos figure { position: relative; }
.fotos img { width: 100%; height: 66mm; object-fit: cover; border-radius: 2mm; display: block; }
.fotos b { position: absolute; left: 2mm; top: 2mm; background: rgba(20,33,61,.85); color: #fff; font-size: 17pt; width: 9mm; height: 9mm;
           border-radius: 50%; display: flex; align-items: center; justify-content: center; }
.fotos figcaption { font-size: 15pt; line-height: 1.2; margin-top: 1.4mm; color: var(--muted); }
.pie { font-size: 16pt; line-height: 1.28; color: #39445c; margin-top: 2.6mm; }
.hip { margin-top: 5mm; border-left: 2.4mm solid var(--orange); background: #fff4e6; border-radius: 2mm; padding: 3mm 4.5mm; font-size: 22pt; }
.hip b { display: block; font-size: 16pt; letter-spacing: .1em; color: #b35a00; text-transform: uppercase; }
.ods { display: flex; flex-wrap: wrap; gap: 2.4mm; margin-top: 2mm; }
.ods span { font-size: 18pt; border: 0.5mm solid var(--navy); border-radius: 8mm; padding: 0.8mm 3.5mm 0.8mm 1mm; display: inline-flex; align-items: center; gap: 2mm; }
.ods span i { font-style: normal; background: var(--navy); color: #fff; font-weight: 700; border-radius: 50%; width: 8mm; height: 8mm; display: inline-flex; align-items: center; justify-content: center; font-size: 15pt; }
.ods span.cond { border-style: dashed; }
.ods-nota { font-size: 19pt; margin-top: 4mm; }

.qpc { display: grid; grid-template-columns: 40mm 1fr; gap: 2.6mm 4mm; margin-top: 4mm; font-size: 22pt; }
.qpc dt { font-weight: 700; color: #fff; background: var(--violet); border-radius: 2mm; padding: 1mm 3mm; align-self: start; text-align: center; }

.kw { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3.4mm; }
.kw div { text-align: center; font-size: 19pt; line-height: 1.2; }
.kw .ic { width: 24mm; height: 24mm; margin: 0 auto 2mm; border-radius: 50%; background: var(--orange); padding: 4.5mm; }
.req { margin-top: 5mm; display: flex; flex-wrap: wrap; gap: 2.2mm; align-items: center; font-size: 19pt; }
.req b { color: #b35a00; margin-right: 1mm; }
.req span { background: #fff4e6; border: 0.5mm solid var(--orange); border-radius: 8mm; padding: 0.8mm 3.5mm; }

.pilares { display: grid; grid-template-columns: 1fr 1fr; gap: 3.4mm; }
.pilar { border: 0.5mm solid var(--line); border-top: 2.4mm solid var(--c); border-radius: 2.4mm; padding: 2.6mm 3.4mm; display: grid;
         grid-template-columns: 15mm 1fr; gap: 0 3mm; font-size: 18.5pt; line-height: 1.22; }
.pilar .ic { width: 15mm; height: 15mm; border-radius: 50%; background: var(--c); padding: 2.6mm; grid-row: span 2; }
.pilar h3 { font-size: 20pt; line-height: 1.15; margin-bottom: 1mm; }
svg.bucle { width: 100%; height: auto; display: block; margin-top: 3mm; }
svg.bucle text { font-family: FUENTE; }
.b-n { font-size: 9.4px; font-weight: 700; fill: #14213d; }
.b-w { font-size: 8.4px; font-weight: 700; fill: #fff; }
.b-cen { font-size: 15px; font-weight: 700; fill: #5a6680; }
.b-no, .b-si { font-size: 10px; font-weight: 700; fill: #1f63d6; }
.b-si { fill: #14213d; }
.b-o { font-size: 9.4px; font-weight: 700; fill: #b35a00; }
.b-c { font-size: 7.4px; font-weight: 700; fill: #14213d; }

/* ---------- visor 3D ---------- */
.visor { position: relative; flex: 1; min-height: 0; border-radius: 3mm; background: radial-gradient(circle at 50% 40%, #ffffff 0%, #eef1f8 70%); }
.visor canvas, .visor img.impresion { position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; }
.visor img.impresion { display: none; object-fit: contain; }
.pestanas { display: flex; gap: 2mm; margin-bottom: 3mm; flex-wrap: wrap; }
.pestanas button { font: 700 17pt FUENTE; border: 0.5mm solid var(--navy); background: #fff; color: var(--navy); border-radius: 8mm; padding: 1.2mm 4.5mm; cursor: pointer; }
.pestanas button.activo { background: var(--navy); color: #fff; }
.pestanas .ctl { margin-left: auto; display: flex; align-items: center; gap: 2mm; font-size: 15pt; color: var(--muted); }
.pestanas input[type=range] { width: 40mm; accent-color: var(--violet); }
.ampliar { position: absolute; right: 3mm; top: 3mm; z-index: 2; font: 700 15pt FUENTE; border: 0; background: rgba(20,33,61,.82); color: #fff; border-radius: 2mm; padding: 1.2mm 3mm; cursor: pointer; }
.titulo-modelo { position: absolute; left: 4mm; top: 3mm; z-index: 2; font-size: 17pt; font-weight: 700; color: var(--muted); }
.leyenda { display: grid; grid-template-columns: 1fr 1fr; gap: 1.4mm 4mm; font-size: 16pt; margin-top: 3mm; line-height: 1.2; }
.leyenda span { display: flex; gap: 2.4mm; align-items: center; }
.leyenda span::before { content: ""; flex: none; width: 6mm; height: 6mm; border-radius: 1.4mm; background: var(--c); }
.visor:fullscreen { background: #fff; }

/* ---------- evidencia ---------- */
.evid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; }
.evid .tarjeta { border: 0.5mm solid var(--line); border-radius: 2.4mm; overflow: hidden; cursor: pointer; background: #f7f8fc; }
.evid .mini { position: relative; height: 92mm; background: radial-gradient(circle at 50% 40%, #fff, #e9edf6); }
.evid .mini canvas, .evid .mini img { position: absolute; inset: 0; width: 100%; height: 100%; }
.evid .mini img { display: none; object-fit: contain; }
.evid .txt { padding: 2mm 2.6mm 2.6mm; font-size: 16.5pt; line-height: 1.2; }
.evid .txt b { display: block; font-size: 18pt; }
.evid .txt i { font-style: normal; color: var(--muted); font-size: 14pt; }

/* ---------- tabla ---------- */
table.cmp { width: 100%; border-collapse: separate; border-spacing: 0; table-layout: fixed; font-size: 19pt; line-height: 1.22; }
table.cmp th, table.cmp td { padding: 2.6mm 1.8mm; vertical-align: top; text-align: left; border-bottom: 0.4mm solid #e1e6ef; }
table.cmp thead th { background: var(--navy); color: #fff; font-size: 19pt; }
table.cmp thead th.prop { background: var(--orange); }
table.cmp thead th small { display: block; font-weight: 400; font-size: 13pt; opacity: .9; }
table.cmp thead tr.banda th { background: #fff; color: var(--muted); font-size: 13pt; letter-spacing: .08em; text-transform: uppercase; text-align: center; padding: 1mm; }
table.cmp thead tr.banda th.ev { border-bottom: 0.8mm solid var(--navy); }
table.cmp thead tr.banda th.hy { border-bottom: 0.8mm solid var(--orange); color: #b35a00; }
table.cmp tbody th { background: #f2f4f9; font-weight: 700; }
table.cmp td.prop { background: #fff6ec; }
.pill { display: inline-block; font-size: 15.5pt; font-weight: 700; border-radius: 6mm; padding: 0.4mm 2.4mm; white-space: nowrap; }
.pill.nr { background: #e6e9f0; color: #4b556b; }
.pill.am { border: 0.45mm dashed var(--orange); color: #b35a00; background: #fff; }
.pill.vf { background: #fff0c2; color: #7a5a00; border: 0.35mm solid #e2c055; }
.pill.tbd { border: 0.35mm solid #c6cdd9; color: #4b556b; background: #fff; font-weight: 600; }
.clave { font-size: 13.5pt; color: var(--muted); margin-top: 2mm; line-height: 1.6; }

.concl .lista li { font-size: 24pt; }
.concl .lista li::before { background: var(--orange); }
.futuras { margin-top: 4mm; font-size: 19pt; font-weight: 700; color: var(--muted); }
.futuras div { display: flex; flex-wrap: wrap; gap: 2.2mm; margin-top: 1.6mm; }
.futuras span { font-weight: 400; background: var(--navy); color: #fff; border-radius: 2mm; padding: 1mm 3.4mm; font-size: 18.5pt; }

.refs .cuerpo { display: grid; grid-template-columns: 1fr 62mm; gap: 5mm; align-items: start; }
.refs p { font-size: 16.5pt; line-height: 1.25; padding-left: 7mm; text-indent: -7mm; }
.refs p + p { margin-top: 2mm; }
.qr { text-align: center; font-size: 14pt; line-height: 1.2; color: var(--muted); }
.qr img { width: 62mm; height: 62mm; display: block; margin-bottom: 1.6mm; border: 0.5mm solid var(--line); border-radius: 2mm; }
.qr b { color: var(--ink); }
.nav { position: absolute; left: 15.5mm; right: 15.5mm; bottom: 4.5mm; display: flex; justify-content: space-between; font-size: 14pt; color: var(--muted); }

/* ---------- barra para presentar (solo pantalla) ---------- */
.barra { position: fixed; z-index: 10; top: 10px; right: 12px; display: flex; gap: 6px; font: 600 13px FUENTE; opacity: .35; transition: opacity .2s; } .barra:hover { opacity: 1; }
.barra button, .barra a { background: rgba(255,255,255,.95); color: #14213d; border: 0; border-radius: 6px; padding: 7px 11px; cursor: pointer; text-decoration: none; box-shadow: 0 2px 10px rgba(0,0,0,.25); }

@media print {
  html, body { background: #fff; }
  .barra, .ampliar, .pestanas .ctl, .pestanas { display: none !important; }
  #escenario { width: 900mm !important; height: 1200mm !important; }
  .cartel { transform: none !important; box-shadow: none; position: static; }
  .visor canvas, .evid .mini canvas { display: none !important; }
  .visor img.impresion, .evid .mini img { display: block !important; }
}
""".replace("FUENTE", FUENTE)


def cartel_html():
    T_ = T
    fotos = "".join(f'<figure><img src="{src}" alt="{alt}"><b>{l}</b><figcaption>{alt}</figcaption></figure>'
                    for l, src, alt in T_.FOTOS)
    intro = (f'<ul class="lista">{"".join(f"<li>{x}</li>" for x in T_.INTRO)}</ul>'
             f'<div class="fotos">{fotos}</div><p class="pie">{T_.FOTOS_PIE}</p>'
             f'<div class="hip"><b>Hypothesis</b>{T_.HIPOTESIS}</div>'
             f'<p class="ods-nota">{T_.ODS_NOTA}</p><div class="ods">'
             + "".join(f'<span class="{"cond" if c else ""}"><i>{n}</i>SDG {n} · {t}</span>' for n, t, c in T_.ODS) + "</div>")
    objetivo = (f"<p>{T_.OBJETIVO}</p><dl class='qpc'>"
                + "".join(f"<dt>{q}</dt><dd>{r}</dd>" for q, r in T_.OBJETIVO_QPC) + "</dl>")
    trabajador = ('<div class="kw">' + "".join(f'<div><div class="ic">{icono(i)}</div>{t}</div>' for i, t in T_.TRABAJADOR)
                  + '</div><div class="req"><b>Requiere:</b>' + "".join(f"<span>{r}</span>" for r in T_.TRABAJADOR_REQ) + "</div>")
    pilares = ('<div class="pilares">' + "".join(
        f'<div class="pilar" style="--c:{COL[c]}"><div class="ic">{icono(ic)}</div><h3>{n + 1}. {t}</h3><div>{d}</div></div>'
        for n, (c, ic, t, d) in enumerate(T_.PILARES)) + "</div>"
        + diagrama_bucle() + '<p class="pie"><b>Figura 2.</b> Diagrama de flujo del procesamiento en bucle cerrado, '
          'con la supervisión del investigador (valida, descarta el cultivo o redefine el protocolo).</p>')
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    modelo = (f'<div class="pestanas">{pest}<label class="ctl">Explosión <input id="explosion" type="range" min="0" max="100" value="100"></label></div>'
              '<div class="visor" id="visor"><span class="titulo-modelo" id="titulo-modelo"></span>'
              '<button class="ampliar" id="ampliar">⛶ Ver en grande</button>'
              '<canvas id="lienzo" aria-label="Modelo 3D interactivo"></canvas>'
              '<img class="impresion" src="assets/img/modelo_propuesta.png" alt="Modelo 3D conceptual de la propuesta"></div>'
              '<div class="leyenda">' + "".join(f'<span style="--c:{COL[c]}">{t}</span>' for c, t in T_.MODELO_CAPAS)
              + f'<span style="--c:{COL["ink"]}">Azul = estímulo · Rojo = registro</span></div>'
              '<p class="pie"><b>Figura 3.</b> Modelo conceptual en vista isométrica explosionada (no a escala). '
              'Los modelos giran solos; arrástralos para moverlos o escanea el QR para verlos en tu celular.</p>')
    evid = ('<div class="evid">' + "".join(
        f'<div class="tarjeta" data-modelo="{k}"><div class="mini"><canvas data-mini="{k}"></canvas>'
        f'<img src="assets/img/modelo_{k}_mini.png" alt="Modelo 3D de {n}"></div>'
        f'<div class="txt"><b>{n}</b><i>{c}</i><br>{d}</div></div>' for k, n, c, d in T_.EVIDENCIA)
        + '</div><p class="pie"><b>Figura 4.</b> Modelos 3D de los sistemas publicados (elaboración propia; Brainoware es un esquema).</p>')
    filas = "".join(f"<tr><th>{a}</th><td>{marcas(b)}</td><td>{marcas(c)}</td><td class='prop'>{marcas(d)}</td></tr>"
                    for a, b, c, d in T_.TABLA)
    tabla = ('<table class="cmp"><colgroup><col style="width:24%"><col style="width:25%"><col style="width:25%"><col style="width:26%"></colgroup>'
             '<thead><tr class="banda"><th></th><th colspan="2" class="ev">Evidencia publicada</th><th class="hy">Hipótesis</th></tr>'
             '<tr><th>Criterio</th><th>DishBrain<small>Kagan et al., 2022</small></th><th>Brainoware<small>Cai et al., 2023</small></th>'
             f'<th class="prop">Propuesta híbrida</th></tr></thead><tbody>{filas}</tbody></table>'
             f'<p class="clave">{marcas("[NR:No reportado]")} no aparece en el trabajo · {marcas("[AM:A medir]")} pendiente en la propuesta · '
             f'{marcas("[VF:Verificar]")} confirmar en el artículo</p>')
    concl = (f'<ul class="lista">{"".join(f"<li>{x}</li>" for x in T_.CONCLUSIONES)}</ul>'
             '<div class="futuras">Líneas futuras<div>' + "".join(f"<span>{x}</span>" for x in T_.LINEAS_FUTURAS) + "</div></div>")
    refs = ("<div>" + "".join(f"<p>{r['texto']}</p>" for r in T_.REFERENCIAS) + "</div>"
            '<div class="qr"><img src="assets/qr-referencias.svg" alt="Código QR a las referencias"><b>Escanea:</b> referencias con DOI, '
            "créditos de figuras y modelos 3D</div>")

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
  {patron_neuronal()}
  <div class="logo izq"><img src="assets/img/logo_utm.png" alt="Universidad Tecnológica de Morelia"></div><div class="logo der"><img src="assets/img/logo_miti.png" alt="MITI, generación 2026-2028"></div>
  <h1>{T_.TITULO}<span class="sub">{T_.SUBTITULO}</span></h1>
  <p class="autores">{T_.AUTORES}</p>
  <p class="adscr">{T_.ADSCRIPCION}<br>{T_.MATERIA}</p>
  <div class="dims"><span>① Proceso</span><span>② Tecnología</span><span>③ Trabajador del conocimiento</span></div>
</header>
<main>
  <div class="col">
    {seccion(1, "Abstract", f"<p>{T_.ABSTRACT}</p>", "abstract")}
    {seccion(2, "Introduction and Problem Statement", intro)}
    {seccion(3, "Objetivo general", objetivo)}
    {seccion(4, "Trabajador del conocimiento", trabajador, "crece")}
  </div>
  <div class="col">
    {seccion(5, "Metodología: 4 pilares", pilares)}
    {seccion(6, "Modelo 3D central", modelo, "crece")}
  </div>
  <div class="col">
    {seccion(7, "Evidencia publicada", evid)}
    {seccion(8, "Tabla comparativa", tabla)}
    {seccion(9, "Conclusiones y líneas futuras", concl, "concl crece")}
    {seccion(10, "Referencias", refs, "refs")}
  </div>
</main>
<div class="nav"><span>Orden de lectura: de arriba hacia abajo y de izquierda a derecha (1 → 10).</span><span>Cartel 90 × 120 cm</span></div>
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

  const visor = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta');
  const titulo = document.getElementById('titulo-modelo');
  const botones = [...document.querySelectorAll('.pestanas button')];
  function elegir(k) {{ visor.set(k); titulo.textContent = Modelos3D.MODELS[k].title; botones.forEach(b => b.classList.toggle('activo', b.dataset.modelo === k)); }}
  botones.forEach(b => b.onclick = () => elegir(b.dataset.modelo));
  document.querySelectorAll('.tarjeta').forEach(t => t.onclick = () => elegir(t.dataset.modelo));
  elegir('propuesta');
  const ex = document.getElementById('explosion');
  ex.oninput = () => {{ visor.manualExplode = ex.value / 100; }};
  document.getElementById('ampliar').onclick = () => {{ const v = document.getElementById('visor'); document.fullscreenElement ? document.exitFullscreen() : v.requestFullscreen(); }};
  document.querySelectorAll('canvas[data-mini]').forEach((c, i) => new Modelos3D.Viewer(c, c.dataset.mini, {{ labels: false, yaw: -0.4 + i * 0.5 }}));
}})();
</script>
</body>
</html>
"""


def referencias_html():
    T_ = T
    refs = "".join(f'<li>{r["texto"]} <a href="https://doi.org/{r["doi"]}">Abrir artículo ↗</a></li>' for r in T_.REFERENCIAS)
    cred = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in T_.CREDITOS_FIGURAS)
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in T_.MODELOS)
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Referencias · {T_.TITULO}</title>
<style>
body {{ font-family: {FUENTE}; color: #14213d; margin: 0; background: #eef1f7; line-height: 1.5; }}
header {{ background: linear-gradient(120deg,#0f1c3f,#1d2a64 55%,#3a2378); color: #fff; padding: 28px 20px; }}
header h1 {{ margin: 0 0 6px; font-size: 1.5rem; }} header p {{ margin: 0; color: #dbe3ff; }}
main {{ max-width: 860px; margin: 0 auto; padding: 18px; }}
section {{ background: #fff; border-radius: 12px; padding: 18px 20px; margin-bottom: 16px; box-shadow: 0 1px 6px rgba(20,33,61,.08); }}
h2 {{ margin: 0 0 10px; font-size: 1.2rem; color: #2d2a7a; }}
ol li {{ margin-bottom: 10px; padding-left: 4px; }}
a {{ color: #1f63d6; font-weight: 600; }}
table {{ width: 100%; border-collapse: collapse; font-size: .92rem; }} td {{ border-top: 1px solid #e1e6ef; padding: 6px 4px; vertical-align: top; }}
.visor {{ position: relative; height: 70vh; max-height: 560px; border-radius: 10px; background: radial-gradient(circle at 50% 40%,#fff,#e9edf6); }}
.visor canvas {{ position: absolute; inset: 0; width: 100%; height: 100%; touch-action: none; }}
.pestanas {{ display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 8px; }}
.pestanas button {{ font: 700 .9rem {FUENTE}; border: 2px solid #13224a; background: #fff; color: #13224a; border-radius: 99px; padding: 5px 12px; }}
.pestanas button.activo {{ background: #13224a; color: #fff; }}
.boton {{ display: inline-block; background: #13224a; color: #fff; padding: 9px 14px; border-radius: 8px; text-decoration: none; margin: 4px 6px 0 0; }}
</style></head><body>
<header><h1>{T_.TITULO} {T_.SUBTITULO}</h1><p>{T_.AUTORES} · {T_.ADSCRIPCION}<br>{T_.MATERIA}</p></header>
<main>
<section><h2>Referencias (estilo Harvard)</h2><ol>{refs}</ol></section>
<section><h2>Modelos 3D interactivos</h2><p>Arrastra para girar, pellizca o usa la rueda para acercar; doble toque para restablecer.</p>
<div class="pestanas">{pest}</div><div class="visor"><canvas id="lienzo"></canvas></div></section>
<section><h2>Créditos de las figuras</h2><table>{cred}</table></section>
<section><h2>Cartel completo</h2><a class="boton" href="index.html">Ver cartel interactivo</a><a class="boton" href="cartel-90x120.pdf">Descargar PDF (90 × 120 cm)</a></section>
</main>
<script src="assets/modelos3d.js"></script>
<script>
const v = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta');
const bs = [...document.querySelectorAll('.pestanas button')];
bs.forEach(b => b.onclick = () => {{ v.set(b.dataset.modelo); bs.forEach(x => x.classList.toggle('activo', x === b)); }});
</script>
</body></html>
"""
