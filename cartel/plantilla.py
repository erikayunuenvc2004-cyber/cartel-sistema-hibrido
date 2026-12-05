"""Plantillas HTML/CSS del cartel (90 × 120 cm) y de la página de referencias.

Composición del cartel de ejemplo del curso: título centrado, bloque de autoría, dos columnas de prosa
justificada con encabezados en línea («Resumen.-»), figuras numeradas con pie debajo, tablas numeradas con
título encima, citas numéricas [n] y lista de referencias numerada. Se conservan la tipografía monoespaciada
y la gama aqua del cartel.

Cada bloque lleva data-ed="…": el modo edición (assets/editor.js) lo usa para editar, mover o eliminar el
bloque, y assets/ediciones.js guarda esos cambios.
"""
import json
import re
from . import contenido as T
from . import expedientes as X
from .diagramas import diagrama_bucle, COL

FUENTE = "'PosterMono', 'Anonymous Pro', 'Liberation Mono', monospace"

# ------------------------------------------------------------------ citas numéricas
CITA = re.compile(r"\[@([^\]]+)\]")


def _claves(m):
    return [c.strip().lstrip("@") for c in m.group(1).split(";")]


def numeracion(texto):
    """Número de cada referencia según el orden de su primera cita en el texto del cartel."""
    orden = {}
    for m in CITA.finditer(texto):
        for k in _claves(m):
            orden.setdefault(k, len(orden) + 1)
    validas = {r["clave"] for r in T.REFERENCIAS}
    faltan = set(orden) - validas
    assert not faltan, f"citas sin referencia: {faltan}"
    for r in T.REFERENCIAS:                      # las que no se citan en el cartel van al final
        orden.setdefault(r["clave"], len(orden) + 1)
    return orden


def citar(texto, orden):
    return CITA.sub(lambda m: "[" + ", ".join(str(orden[k]) for k in _claves(m)) + "]", texto)


# citas autor-año de los expedientes y del protocolo → número de la lista del cartel
_ANIO = re.compile(r"((?:19|20)\d{2})")
_PARTE = r"[A-ZÁÉÍÓÚ][\w.\- ]*?(?:, [A-ZÁÉÍÓÚ][\w.\- ]*?)*,? (?:19|20)\d{2}"


def _clave_autor(txt):
    ap = re.sub(r"[^a-z]", "", txt.split()[0].lower().replace("ž", "z"))
    anio = _ANIO.search(txt)
    return f"{ap}{anio.group(1)}" if anio else None


def numerar_autor_anio(texto, orden):
    def grupo(m):
        claves = [_clave_autor(x) for x in m.group(1).split(";")]
        if all(k in orden for k in claves):
            return "[" + ", ".join(str(orden[k]) for k in claves) + "]"
        return m.group(0)
    texto = re.sub(r"\((%s(?:; ?%s)*)\)" % (_PARTE, _PARTE), grupo, texto)

    def narrativa(m):
        k = _clave_autor(m.group(1) + " " + m.group(2))
        return f"{m.group(1)} [{orden[k]}]" if k in orden else m.group(0)
    texto = re.sub(r"([A-ZÁÉÍÓÚ][\wžš]+(?: et al\.| y [A-ZÁÉÍÓÚ][\w]+)?) \(((?:19|20)\d{2})\)", narrativa, texto)
    return re.sub(r"([A-ZÁÉÍÓÚ][\wžš]+ et al\.), ((?:19|20)\d{2})", narrativa, texto)


# ------------------------------------------------------------------ piezas
def _x(k):
    return f' data-exp="{k}"' if k else ""


def par(ed, html, encabezado=None, exp=None, clase=""):
    rh = f'<b class="rh">{encabezado}</b> ' if encabezado else ""
    cl = f' class="{clase}"' if clase else ""
    return f'<p data-ed="{ed}"{cl}{_x(exp)}>{rh}{html}</p>'


def pie(ed, texto):
    return f'<p class="pie" data-ed="{ed}">{texto}</p>'


def _mini(k, alt):
    exp = {"dishbrain": "dishbrain", "brainoware": "brainoware", "propuesta": "modelo3d"}.get(k)
    return (f'<div class="mini" data-modelo="{k}"{_x(exp)}><canvas data-mini="{k}"></canvas>'
            f'<img src="assets/img/modelo_{k}_mini.png" alt="{alt}"></div>')


EXP_FOTOS = {"A": "neuronas", "B": "organoide", "C": "organoide-mea"}
EXP_ESPEC = {"Material biológico": "tejido", "Interfaz": "hdmea", "Codificación": "codificacion",
             "Espigas": "espigas", "Lectura": "lectura", "Datos": "datos"}
EXP_FILAS = {"Interfaz": "hdmea", "Paradigma": "bucle", "Latencia": "nr", "Energía": "nr"}
EXP_REFS = {"kagan2022": "dishbrain", "cai2023": "brainoware", "jordan2024": "neuroplatform"}


def _cuerpo():
    """Columnas del cartel con las citas aún como [@clave]."""
    C = T
    fotos = "".join(f'<figure{_x(EXP_FOTOS.get(l))}><div class="img" style="background-image:url({src})" role="img" '
                    f'aria-label="{alt}"></div><b>{l}</b></figure>' for l, src, alt in C.FOTOS)

    m1, m2 = C.METODO
    pregunta = m1.replace("<i>¿", '<i data-exp="pregunta">¿', 1)
    tabla1 = ('<div class="tabla" data-ed="tabla1" data-exp="brazos">' + pie("tabla1-titulo", C.TABLA1).replace('class="pie"', 'class="pie tit"')
              + '<table class="tab"><thead><tr><th>Brazo</th><th>Condición</th><th>Propósito</th></tr></thead><tbody>'
              + "".join(f"<tr><td class='c'>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in C.BRAZOS)
              + "</tbody></table></div>")
    fig2 = ('<figure class="fig" data-ed="figura2"><div class="bucle-c" data-exp="bucle">' + diagrama_bucle() + "</div>"
            + pie("figura2-pie", C.FIGURA2) + "</figure>")

    col1 = "".join([
        par("resumen", C.RESUMEN, "Resumen.-"),
        par("palabras", C.PALABRAS_CLAVE, "Palabras clave.-"),
        par("revision-1", C.REVISION[0], "Revisión de la literatura.-"),
        par("revision-2", C.REVISION[1]),
        par("revision-3", C.REVISION[2]),
        par("revision-4", C.REVISION[3], exp="conceptos"),
        f'<figure class="fig crece" data-ed="figura1"><div class="fotos">{fotos}</div>{pie("figura1-pie", C.FIGURA1)}</figure>',
        par("metodo-1", pregunta, "Método.-"),
        par("metodo-2", m2, exp="hipotesis"),
        tabla1,
        par("metodo-3", C.METODO_BUCLE),
        fig2,
    ])

    tabla2 = ('<div class="tabla" data-ed="tabla2">' + pie("tabla2-titulo", C.TABLA2).replace('class="pie"', 'class="pie tit"')
              + '<table class="tab espec"><tbody>'
              + "".join(f"<tr{_x(EXP_ESPEC.get(a))}><th>{a}</th><td>{b}</td></tr>" for a, b in C.ESPEC)
              + "</tbody></table></div>")
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in C.MODELOS)
    fig3 = ('<figure class="fig crece" data-ed="figura3">'
            f'<div class="pestanas">{pest}<label class="ctl">Explosión <input id="explosion" type="range" min="0" max="100" value="100"></label></div>'
            '<div class="visor" id="visor" data-exp="modelo3d"><span class="titulo-modelo" id="titulo-modelo"></span>'
            '<button class="ampliar" id="ampliar">⛶ Ver en grande</button>'
            '<canvas id="lienzo" aria-label="Modelo conceptual en 3D"></canvas>'
            '<img class="impresion" src="assets/img/modelo_propuesta.png" alt="Modelo conceptual en 3D de la propuesta"></div>'
            + pie("figura3-pie", C.FIGURA3) + "</figure>")
    a1, a2 = C.ANALISIS
    a1 = a1.replace("Un organoide se considera recuperado", '<span data-exp="recuperacion">Un organoide se considera recuperado', 1)
    a1 = a1.replace("durante 10 ventanas.", "durante 10 ventanas.</span>", 1)
    a2 = a2.replace("Para controlar el sesgo", '<span data-exp="supervision">Para controlar el sesgo', 1)
    a2 = a2.replace("datos anonimizados.", "datos anonimizados.</span>", 1)

    cab = "".join(f'<th>{_mini(k, "Esquema 3D de " + n)}<span class="nom">{n}<small>{c}</small></span></th>'
                  for k, n, c in C.TABLA_COLS)
    filas = "".join(f"<tr><th{_x(EXP_FILAS.get(a))}>{a}</th><td>{b}</td><td>{c}</td><td class='prop'>{d}</td></tr>"
                    for a, b, c, d in C.TABLA)
    tabla3 = ('<div class="tabla" data-ed="tabla3">' + pie("tabla3-titulo", C.TABLA3).replace('class="pie"', 'class="pie tit"')
              + '<table class="tab cmp"><colgroup><col style="width:19%"><col style="width:26%"><col style="width:26%"><col style="width:29%"></colgroup>'
              f'<thead><tr><th></th>{cab}</tr></thead><tbody>{filas}</tbody></table></div>')

    concl = C.CONCLUSIONES.replace("Sus límites", '<span data-exp="limites">Sus límites', 1)
    concl = concl.replace("forma indirecta.", 'forma indirecta.</span>', 1)
    concl = concl.replace("Como trabajo futuro", '<span data-exp="futuro">Como trabajo futuro', 1) + "</span>"

    col2 = "".join([
        tabla2,
        fig3,
        par("metodo-4", a1),
        par("metodo-5", a2),
        par("resultados", C.RESULTADOS, "Resultados esperados.-"),
        tabla3,
        par("conclusiones", concl, "Conclusiones.-"),
        "{REFERENCIAS}",
    ])
    return col1, col2


def _referencias_cartel(orden):
    refs = sorted(T.REFERENCIAS, key=lambda r: orden[r["clave"]])
    lis = "".join(f'<li{_x(EXP_REFS.get(r["clave"]))}><span class="n">[{orden[r["clave"]]}]</span>{r["corta"]}</li>' for r in refs)
    qr = ('<div class="qr-bloque" data-ed="qr"><img src="assets/qr-cartel.svg" alt="Código QR al cartel interactivo">'
          '<p>Versión interactiva del cartel, protocolo completo y referencias con DOI.'
          f'<small>{T.URL_SITIO.replace("https://", "")}</small></p></div>')
    return (f'<div class="refs" data-ed="referencias"><p class="rh-sola">Referencias</p><ol>{lis}</ol></div>{qr}')


# ------------------------------------------------------------------ estilos
CSS = r"""
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf') format('truetype'); font-weight: 400; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf') format('truetype'); font-weight: 700; }
@font-face { font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf') format('truetype'); font-style: italic; }
@page { size: 900mm 1200mm; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
:root { --tinta:#042f2e; --acento:#0f766e; --tenue:#4f7a76; --linea:rgba(4,47,46,.26); --fondo:#effcf9; --palido:#ccfbf1; }
html, body { background:#cde5e1; font-family: FUENTE; color: var(--tinta); }
body { overflow: hidden; }
#escenario { position: fixed; inset: 0; overflow: hidden; touch-action: none; cursor: grab; }
#escenario.moviendo { cursor: grabbing; }
#escenario.moviendo * { cursor: grabbing !important; }
.cartel { width: 900mm; height: 1200mm; position: absolute; top: 0; left: 0; transform-origin: 0 0; overflow: hidden;
          background: #fff; font-size: 22.5pt; line-height: 1.35; -webkit-print-color-adjust: exact; print-color-adjust: exact;
          display: flex; flex-direction: column; padding: 16mm 30mm 0; }
b, strong { font-weight: 700; }

/* ---------- encabezado: título centrado y autoría ---------- */
header { display: grid; grid-template-columns: 108mm 1fr 108mm; align-items: center; gap: 8mm; }
.logo { display: flex; align-items: center; justify-content: center; }
.logo img { max-width: 100%; max-height: 100%; display: block; }
.logo.utm { height: 46mm; } .logo.miti { height: 84mm; }
.titulo { text-align: center; }
h1 { font-size: 54pt; line-height: 1.1; font-weight: 700; letter-spacing: -0.035em; }
h1 .sub { display: block; font-size: 38pt; font-weight: 400; color: var(--acento); margin-top: 2mm; letter-spacing: -0.02em; }
.autoria { margin-top: 7mm; font-size: 22pt; line-height: 1.3; color: var(--tinta); }
.autoria b { display: block; font-size: 28pt; }
.autoria span { display: block; color: var(--tenue); }
.regla { height: 1.2mm; background: var(--acento); margin: 9mm 0 10mm; }

/* ---------- cuerpo a dos columnas ---------- */
main { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 1fr; column-gap: 24mm; padding-bottom: 14mm; }
.col { display: flex; flex-direction: column; min-height: 0; }
.col > * + * { margin-top: 5.5mm; }
.col > p { text-align: justify; hyphens: auto; -webkit-hyphens: auto; }
.rh { color: var(--acento); }
.col > p + p:not(:has(.rh)) { margin-top: 3.5mm; }
i { font-style: italic; }

.fig { display: flex; flex-direction: column; }
.fig.crece { flex: 1 1 auto; min-height: 0; }
.pie { font-size: 18.5pt; line-height: 1.28; text-align: center; color: var(--tenue); margin-top: 2.5mm; }
.pie.tit { margin: 0 0 2mm; color: var(--tinta); }
.fotos { flex: 1 1 auto; min-height: 125mm; display: grid; grid-template-columns: repeat(3, 1fr); gap: 3mm; }
.fotos figure { position: relative; border: 0.4mm solid var(--tinta); min-height: 0; }
.fotos .img { position: absolute; inset: 0; background-size: cover; background-position: center; image-rendering: pixelated; }
.fotos b { position: absolute; left: 0; top: 0; background: var(--tinta); color: #fff; font-size: 16pt; padding: 0 2mm; }
.bucle-c { width: 60%; margin: 0 auto; }
svg.bucle { width: 100%; height: auto; display: block; }
svg.bucle text { font-family: FUENTE; }
.b-n { font-size: 9.2px; font-weight: 700; fill: #042f2e; }
.b-num { font-size: 10px; font-weight: 700; fill: #fff; }
.b-s { font-size: 7.6px; fill: #4f7a76; }
.b-w { font-size: 8.6px; font-weight: 700; fill: #fff; }
.b-r { font-size: 7.4px; font-weight: 700; fill: #0f766e; }
.b-o { font-size: 9.4px; font-weight: 700; fill: #134e4a; }
.b-c { font-size: 7.4px; font-weight: 700; fill: #042f2e; }

/* ---------- tablas (título encima, filas sombreadas como en el ejemplo) ---------- */
table.tab { width: 100%; border-collapse: collapse; font-size: 18.5pt; line-height: 1.24; }
table.tab th, table.tab td { text-align: left; vertical-align: top; padding: 1.4mm 2.4mm; }
table.tab thead th { background: var(--tinta); color: #fff; font-weight: 700; }
table.tab tbody tr:nth-child(odd) { background: var(--fondo); }
table.tab tbody th { color: var(--acento); font-weight: 700; }
table.tab td.c { text-align: center; font-weight: 700; }
table.espec th { width: 30%; }
table.cmp { table-layout: fixed; font-size: 17.5pt; }
table.cmp thead th { background: none; color: var(--tinta); vertical-align: bottom; padding: 0 1mm 1.4mm; border-bottom: 0.6mm solid var(--tinta); }
table.cmp thead .mini { position: relative; height: 50mm; cursor: pointer; background: radial-gradient(circle at 50% 45%, #fff, var(--fondo)); }
table.cmp thead .mini canvas, table.cmp thead .mini img { position: absolute; inset: 0; width: 100%; height: 100%; }
table.cmp thead .mini img { display: none; object-fit: contain; }
table.cmp thead .nom { display: block; margin-top: 1mm; font-size: 17pt; text-align: center; }
table.cmp thead .nom small { display: block; font-weight: 400; font-size: 14pt; color: var(--tenue); }
table.cmp td.prop { background: var(--palido); }

/* ---------- figura 3: visor 3D ---------- */
.visor { position: relative; flex: 1 1 auto; min-height: 150mm; border: 0.4mm solid var(--tinta);
         background: radial-gradient(circle at 50% 45%, #ffffff 0%, var(--fondo) 75%); }
.visor canvas, .visor img.impresion { position: absolute; inset: 0; width: 100%; height: 100%; display: block; touch-action: none; cursor: grab; }
.visor img.impresion { display: none; object-fit: contain; }
.pestanas { display: flex; gap: 2mm; flex-wrap: wrap; align-items: center; margin-bottom: 2mm; }
.pestanas button { font: 700 14pt FUENTE; border: 0.4mm solid var(--tinta); background: #fff; color: var(--tinta); padding: 0.4mm 3mm; cursor: pointer; }
.pestanas button.activo { background: var(--tinta); color: #fff; }
.pestanas .ctl { margin-left: auto; display: flex; align-items: center; gap: 2mm; font-size: 13pt; color: var(--tenue); }
.pestanas input[type=range] { width: 36mm; accent-color: #0f766e; }
.ampliar { position: absolute; right: 3mm; top: 3mm; z-index: 2; font: 700 13pt FUENTE; border: 0.4mm solid var(--tinta); background: #fff; color: var(--tinta); padding: 0.6mm 2.4mm; cursor: pointer; }
.titulo-modelo { position: absolute; left: 4mm; top: 3mm; z-index: 2; font-size: 14pt; font-weight: 700; color: var(--acento); letter-spacing: .06em; text-transform: uppercase; }
.visor:fullscreen { background: #fff; }

/* ---------- referencias y QR ---------- */
.refs { margin-top: auto !important; }
.rh-sola { font-weight: 700; color: var(--acento); }
.refs ol { list-style: none; font-size: 14.5pt; line-height: 1.24; margin-top: 1.5mm; }
.refs li { padding-left: 13mm; text-indent: -13mm; }
.refs li + li { margin-top: 0.9mm; }
.refs .n { display: inline-block; width: 13mm; text-indent: 0; font-weight: 700; }
.qr-bloque { display: grid; grid-template-columns: 40mm 1fr; gap: 5mm; align-items: center; border-top: 0.4mm solid var(--linea); padding-top: 3mm; }
.qr-bloque img { width: 100%; display: block; }
.qr-bloque p { font-size: 17pt; line-height: 1.3; }
.qr-bloque small { display: block; font-size: 13pt; color: var(--tenue); margin-top: 1mm; }
.nav { position: absolute; left: 30mm; right: 30mm; bottom: 4mm; display: flex; justify-content: space-between; font-size: 12pt; color: var(--tenue); letter-spacing: .1em; }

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
  .barra, .ampliar, .pestanas, .ed-ui { display: none !important; }
  body { overflow: visible; }
  #escenario { position: static !important; overflow: visible !important; width: 900mm !important; height: 1200mm !important; }
  .cartel { transform: none !important; position: static; }
  .visor canvas, .mini canvas { display: none !important; }
  .visor img.impresion, .mini img { display: block !important; }
}
""".replace("FUENTE", FUENTE)


def _v(ruta):
    """ruta?v=<huella del archivo>: al cambiar el archivo cambia la dirección y ningún navegador usa la copia vieja."""
    import hashlib, pathlib
    f = pathlib.Path(__file__).resolve().parent.parent / ruta
    return f"{ruta}?v={hashlib.sha1(f.read_bytes()).hexdigest()[:8]}" if f.exists() else ruta


def cartel_html():
    C = T
    col1, col2 = _cuerpo()
    orden = numeracion(col1 + col2)
    col2 = col2.replace("{REFERENCIAS}", _referencias_cartel(orden))
    col1, col2 = citar(col1, orden), citar(col2, orden)
    exps = json.loads(numerar_autor_anio(json.dumps(X.EXPEDIENTES, ensure_ascii=False), orden))
    exp_json = json.dumps(exps, ensure_ascii=False).replace("</", "<\\/")
    script = SCRIPT
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{C.TITULO}: {C.SUBTITULO.lower()}</title>
<style>{CSS}</style>
<link rel="stylesheet" href="{_v("assets/expedientes.css")}">
<link rel="stylesheet" href="{_v("assets/editor.css")}">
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
  <div class="logo utm" data-ed="logo-utm"><img src="assets/img/logo_utm.png" alt="Universidad Tecnológica de Morelia"></div>
  <div class="titulo">
    <h1 data-ed="titulo">{C.TITULO}:<span class="sub">{C.SUBTITULO.lower()}</span></h1>
    <p class="autoria" data-ed="autoria"><b>{C.AUTORES}</b><span>{C.ADSCRIPCION}</span><span>{C.MATERIA}</span></p>
  </div>
  <div class="logo miti" data-ed="logo-miti"><img src="assets/img/logo_miti.png" alt="MITI, generación 2026-2028"></div>
</header>
<div class="regla"></div>
<main>
  <div class="col">{col1}</div>
  <div class="col">{col2}</div>
</main>
<div class="nav"><span>{C.AUTORES.upper()} // MITI-UTM // 2026</span><span>{C.URL_SITIO.replace("https://", "")}</span></div>
</div>
</div>
<script src="{_v("assets/modelos3d.js")}"></script>
<script src="{_v("assets/ediciones.js")}"></script>
<script src="{_v("assets/editor.js")}"></script>
<script id="exp-datos" type="application/json">{exp_json}</script>
<script src="{_v("assets/expedientes.js")}"></script>
{script}
</body>
</html>
"""


SCRIPT = r"""<script>
(function () {
  const PX = 3.7795275591, W = 900 * PX, H = 1200 * PX;
  const esc = document.getElementById('escenario'), cartel = document.getElementById('cartel');
  // zoom y desplazamiento: rueda del ratón, arrastre, pellizco con dos dedos y teclas + − 0
  let s = 1, tx = 0, ty = 0, modo = 'ajustar';
  const visores = [];
  const ajuste = () => Math.min(innerWidth / W, innerHeight / H);
  const nivel = document.getElementById('nivel');
  function pintar() {
    const w = W * s, h = H * s, vw = innerWidth, vh = innerHeight;
    tx = w <= vw ? (vw - w) / 2 : Math.min(0, Math.max(vw - w, tx));
    ty = h <= vh ? (vh - h) / 2 : Math.min(0, Math.max(vh - h, ty));
    cartel.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + s + ')';
    nivel.textContent = Math.round(s / ajuste() * 100) + ' %';
    dispatchEvent(new Event('cartel-vista'));
    clearTimeout(pintar.t); pintar.t = setTimeout(() => visores.forEach(v => v.resize()), 160);   // nitidez de los modelos al zoom
  }
  function zoomEn(f, x, y) {
    const n = Math.max(ajuste(), Math.min(2.5, s * f));
    tx = x - (x - tx) * n / s; ty = y - (y - ty) * n / s; s = n; modo = 'libre'; pintar();
  }
  function encuadrar(m) {
    modo = m;
    if (m === 'ajustar') s = ajuste();
    else if (m === 'ancho') { s = innerWidth / W; tx = 0; ty = 0; }
    pintar();
  }
  addEventListener('resize', () => modo === 'libre' ? (s = Math.max(s, ajuste()), pintar()) : encuadrar(modo));
  encuadrar('ajustar');
  document.getElementById('b-ajustar').onclick = () => encuadrar('ajustar');
  document.getElementById('b-ancho').onclick = () => encuadrar('ancho');
  document.getElementById('b-mas').onclick = () => zoomEn(1.4, innerWidth / 2, innerHeight / 2);
  document.getElementById('b-menos').onclick = () => zoomEn(1 / 1.4, innerWidth / 2, innerHeight / 2);
  // en modo edición, arrastrar el bloque seleccionado lo mueve en lugar de desplazar el cartel
  const libre = el => !el.closest('#lienzo, input, button, select, label, a, iframe, .ed-ui, [contenteditable="true"]')
                      && !(document.body.classList.contains('editando') && el.closest('.ed-sel'));
  esc.addEventListener('wheel', e => {
    if (e.target.closest('#lienzo')) return;            // en el visor 3D la rueda acerca el modelo
    e.preventDefault(); e.stopPropagation();
    zoomEn(Math.exp(-Math.max(-60, Math.min(60, e.deltaY * (e.deltaMode ? 30 : 1))) * 0.004), e.clientX, e.clientY);
  }, { passive: false, capture: true });
  const dedos = new Map(); let ini = null, movido = false;
  esc.addEventListener('pointerdown', e => {
    if (e.button > 0 || !libre(e.target)) return;
    dedos.set(e.pointerId, [e.clientX, e.clientY]); movido = false;
    ini = { tx, ty, s, p: [...dedos.values()] };
  });
  addEventListener('pointermove', e => {
    if (!dedos.has(e.pointerId) || !ini) return;
    dedos.set(e.pointerId, [e.clientX, e.clientY]);
    const p = [...dedos.values()];
    if (p.length !== ini.p.length) { ini = { tx, ty, s, p }; return; }
    const c = q => [(q[0][0] + (q[1] ? q[1][0] : q[0][0])) / 2, (q[0][1] + (q[1] ? q[1][1] : q[0][1])) / 2];
    const [x0, y0] = c(ini.p), [x1, y1] = c(p);
    if (!movido && Math.hypot(x1 - x0, y1 - y0) < 5 && p.length < 2) return;
    if (!movido) { movido = true; esc.classList.add('moviendo'); }
    let n = ini.s;
    if (p.length >= 2) n = Math.max(ajuste(), Math.min(2.5, ini.s * Math.hypot(p[1][0] - p[0][0], p[1][1] - p[0][1]) /
                                                         Math.max(1, Math.hypot(ini.p[1][0] - ini.p[0][0], ini.p[1][1] - ini.p[0][1]))));
    s = n; tx = x1 - (x0 - ini.tx) * n / ini.s; ty = y1 - (y0 - ini.ty) * n / ini.s; modo = 'libre'; pintar();
  });
  const soltar = e => { if (!dedos.delete(e.pointerId)) return; ini = dedos.size ? { tx, ty, s, p: [...dedos.values()] } : null; if (!dedos.size) esc.classList.remove('moviendo'); };
  addEventListener('pointerup', soltar); addEventListener('pointercancel', soltar);
  // un arrastre no debe abrir el expediente sobre el que terminó
  addEventListener('click', e => { if (movido) { e.stopPropagation(); e.preventDefault(); movido = false; } }, true);
  // al recorrer expedientes con ← →, llevar a la vista la zona del cartel si quedó fuera
  window.Cartel = { escala: () => s, mostrar(el) {
    const r = el.getBoundingClientRect();
    if (r.left >= 0 && r.right <= innerWidth && r.top >= 0 && r.bottom <= innerHeight) return;
    tx += innerWidth / 2 - (r.left + r.width / 2); ty += innerHeight / 2 - (r.top + r.height / 2); pintar();
  } };
  addEventListener('keydown', e => {
    if ((e.target.closest && e.target.closest('input, textarea, [contenteditable="true"]')) || document.querySelector('#exp-raiz.abierto, #exp-luz.abierto')) return;
    if (document.body.classList.contains('editando') && (e.ctrlKey || e.metaKey)) return;
    if (e.key === '+' || e.key === '=') zoomEn(1.4, innerWidth / 2, innerHeight / 2);
    else if (e.key === '-') zoomEn(1 / 1.4, innerWidth / 2, innerHeight / 2);
    else if (e.key === '0') encuadrar('ajustar');
  });
  document.getElementById('b-marcas').onclick = () => document.body.classList.toggle('sin-marcas');
  document.getElementById('b-completa').onclick = () => document.fullscreenElement ? document.exitFullscreen() : document.documentElement.requestFullscreen();

  const visor = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', { mono: true, aqua: true });
  visores.push(visor);
  const titulo = document.getElementById('titulo-modelo');
  const botones = [...document.querySelectorAll('.pestanas button')];
  function elegir(k) { visor.set(k); titulo.textContent = '▸ ' + Modelos3D.MODELS[k].title; botones.forEach(b => b.classList.toggle('activo', b.dataset.modelo === k)); }
  botones.forEach(b => b.onclick = () => elegir(b.dataset.modelo));
  document.querySelectorAll('.mini').forEach(t => t.onclick = () => elegir(t.dataset.modelo));
  elegir('propuesta');
  const ex = document.getElementById('explosion');
  ex.oninput = () => { visor.manualExplode = ex.value / 100; };
  document.getElementById('ampliar').onclick = () => { const v = document.getElementById('visor'); document.fullscreenElement ? document.exitFullscreen() : v.requestFullscreen(); };
  document.querySelectorAll('canvas[data-mini]').forEach((c, i) => visores.push(new Modelos3D.Viewer(c, c.dataset.mini, { labels: false, aqua: true, zoom: 1.25, yaw: -0.4 + i * 0.5 })));
  window.Cartel.visores = visores;
})();
</script>"""


def referencias_html():
    C = T
    col1, col2 = _cuerpo()
    orden = numeracion(col1 + col2)
    conv = lambda t: numerar_autor_anio(t, orden)

    def enlace(r):
        return f'https://doi.org/{r["doi"]}' if "doi" in r else r["url"]
    refs = "".join(f'<li value="{orden[r["clave"]]}">{r["texto"]} <a href="{enlace(r)}">ABRIR ↗</a></li>'
                   for r in sorted(C.REFERENCIAS, key=lambda r: orden[r["clave"]]))
    proto = "".join('<h3>' + t + '</h3><dl class="proto">'
                    + "".join(f"<dt>{a}</dt><dd>{conv(b)}</dd>" for a, b in filas) + "</dl>"
                    for t, filas in C.PROTOCOLO)
    cred = "".join(f"<tr><td>{a}</td><td>{conv(b)}</td><td>{c}</td></tr>" for a, b, c in C.CREDITOS_FIGURAS)
    pest = "".join(f'<button data-modelo="{k}" class="{"activo" if k == "propuesta" else ""}">{v}</button>' for k, v in C.MODELOS)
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
    limg = "".join(f'<li>{conv(it["pie"])} {conv(it["credito"])}' + (f' <a href="{it["enlace"]}">FUENTE ↗</a>' if it.get("enlace") else "") + "</li>"
                   for it in imgs.values())
    return f"""<!DOCTYPE html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bibliografía · {C.TITULO}</title>
<style>
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Regular.ttf'); font-weight: 400; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Bold.ttf'); font-weight: 700; }}
@font-face {{ font-family: 'PosterMono'; src: url('assets/fuentes/AnonymousPro-Italic.ttf'); font-style: italic; }}
body {{ font-family: {FUENTE}; color: #042f2e; margin: 0; background: #fff; line-height: 1.55; }}
header {{ border-bottom: 2px solid #0f766e; padding: 22px 18px; }}
header small {{ color: #0f766e; letter-spacing: .2em; font-size: .75rem; font-weight: 700; }}
header h1 {{ margin: 6px 0; font-size: 1.35rem; }}
header p {{ margin: 0; font-size: .9rem; color: #4f7a76; }}
main {{ max-width: 860px; margin: 0 auto; padding: 16px; }}
section {{ border-top: 1px solid rgba(4,47,46,.3); padding: 16px 4px; margin-bottom: 8px; }}
h2 {{ margin: 0 0 10px; font-size: 1.05rem; color: #0f766e; }}
ol li {{ margin-bottom: 12px; }}
ol.num {{ padding-left: 3.2em; }}
ol.num li::marker {{ content: "[" counter(list-item) "]  "; font-weight: 700; }}
a {{ color: #0f766e; font-weight: 700; }}
h3 {{ margin: 18px 0 6px; font-size: .95rem; border-bottom: 1px solid rgba(4,47,46,.25); padding-bottom: 4px; }}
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
<header><small>MITI // UTM MORELIA // BIBLIOGRAFÍA</small><h1>{C.TITULO}: {C.SUBTITULO.lower()}</h1><p>{C.AUTORES} · {C.ADSCRIPCION}<br>{C.MATERIA}</p>
<a class="boton lleno" href="index.html">◂ CARTEL INTERACTIVO</a><a class="boton" href="cartel-90x120.pdf">PDF 90 × 120 CM</a>
<nav class="indice"><a href="#referencias">Referencias</a><a href="#protocolo">Protocolo</a><a href="#material">Videos e imágenes</a><a href="#modelos">Modelos 3D</a><a href="#creditos">Créditos</a></nav></header>
<main>
<section id="referencias"><h2>Referencias</h2><p>Numeradas en el orden en que se citan en el cartel, con todos los autores y su DOI.</p><ol class="num">{refs}</ol></section>
<section id="protocolo"><h2>Protocolo completo</h2><p>Decisiones de diseño, no resultados; los parámetros tomados de trabajos publicados citan su fuente.</p>{proto}</section>
<section id="material" class="material"><h2>Videos de los expedientes</h2><ol>{lvid}</ol><h2>Imágenes de los expedientes</h2><ol>{limg}</ol></section>
<section id="modelos"><h2>Modelos 3D</h2>
<div class="pestanas">{pest}</div><div class="visor"><canvas id="lienzo"></canvas></div></section>
<section id="creditos"><h2>Créditos de las figuras</h2><table>{cred}</table></section>
</main>
<script src="assets/modelos3d.js"></script>
<script>
const v = new Modelos3D.Viewer(document.getElementById('lienzo'), 'propuesta', {{ mono: true, aqua: true }});
const bs = [...document.querySelectorAll('.pestanas button')];
bs.forEach(b => b.onclick = () => {{ v.set(b.dataset.modelo); bs.forEach(x => x.classList.toggle('activo', x === b)); }});
</script>
</body></html>
"""
