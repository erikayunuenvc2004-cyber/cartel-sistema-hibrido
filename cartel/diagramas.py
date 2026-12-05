"""Diagramas e íconos en SVG generados con Python."""
import math
import random

COL = {"blue": "#3d8bff", "red": "#ff5a67", "green": "#39e58c", "orange": "#ffad33",
       "violet": "#b77dff", "ink": "#9fdcff", "muted": "#5f87a8"}
NODO = "#081a2e"   # relleno de los nodos (fondo de pantalla)

# ------------------------------------------------------------------ íconos (24x24, trazo)
_ICON = {
    "matraz": '<path d="M9 3h6M10 3v6L5 19a1.5 1.5 0 0 0 1.3 2h11.4a1.5 1.5 0 0 0 1.3-2L14 9V3"/><path d="M7.5 15h9"/><circle cx="11" cy="17.5" r=".8"/><circle cx="14" cy="16.5" r=".8"/>',
    "chip": '<rect x="6" y="6" width="12" height="12" rx="1.5"/><path d="M9 2v4M12 2v4M15 2v4M9 18v4M12 18v4M15 18v4M2 9h4M2 12h4M2 15h4M18 9h4M18 12h4M18 15h4"/><circle cx="10" cy="10" r=".7"/><circle cx="14" cy="10" r=".7"/><circle cx="10" cy="14" r=".7"/><circle cx="14" cy="14" r=".7"/>',
    "espiga": '<path d="M2 14h5l2-9 3 15 2.5-11 1.5 5H22"/>',
    "bucle": '<path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/>',
    "protocolo": '<rect x="5" y="4" width="14" height="17" rx="2"/><path d="M9 4V2.8h6V4M8.5 10h7M8.5 13.5h7M8.5 17h4"/>',
    "cultivo": '<ellipse cx="12" cy="15" rx="9" ry="4"/><path d="M3 15v2c0 2.2 4 4 9 4s9-1.8 9-4v-2"/><circle cx="9" cy="14.5" r="1"/><circle cx="13.5" cy="15.5" r="1"/><circle cx="15" cy="13.5" r=".8"/><path d="M12 3v5M9.5 5.5h5"/>',
    "senal": '<path d="M2 12h4l2-6 3 12 2-8 1.5 4H16"/><path d="M16.5 16.5l2 2 3.5-4.5"/>',
    "decision": '<path d="M12 21v-7M12 14L6 8M12 14l6-6"/><path d="M4 4l4 .2L7.8 8M20 4l-4 .2.2 3.8"/>',
    "equipo": '<circle cx="8" cy="8" r="3"/><circle cx="16.5" cy="9" r="2.5"/><path d="M2.5 20c0-3.5 2.5-6 5.5-6s5.5 2.5 5.5 6M13.5 14.6c.9-.6 1.9-.9 3-.9 2.6 0 4.5 2.1 4.5 5.3"/>',
}


def icono(nombre, color="#fff", grosor=1.8):
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="{color}" stroke-width="{grosor}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{_ICON[nombre]}</svg>')


# ------------------------------------------------------------------ patrón neuronal de la cabecera
def patron_neuronal(ancho=900, alto=190, semilla=4, n=70):
    r = random.Random(semilla)
    P = [(r.uniform(0, ancho), r.uniform(0, alto)) for _ in range(n)]
    s = [f'<svg class="patron" viewBox="0 0 {ancho} {alto}" preserveAspectRatio="xMidYMid slice" aria-hidden="true">']
    for i, a in enumerate(P):
        for b in P[i + 1:]:
            d = math.dist(a, b)
            if d < 70:
                s.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" '
                         f'stroke="#9fb4ff" stroke-opacity="{0.35 * (1 - d / 70):.2f}" stroke-width="0.6"/>')
    for x, y in P:
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r.uniform(1, 2.4):.1f}" fill="#c9d6ff" fill-opacity="0.55"/>')
    s.append("</svg>")
    return "".join(s)


# ------------------------------------------------------------------ diagrama del bucle cerrado
def diagrama_bucle():
    """Figura 2: el procesamiento como un bucle cerrado, con la supervisión del investigador."""
    W, H = 300, 300
    cx, cy, R = 150, 132, 100
    nodos = [  # (texto en líneas, color, estilo)
        (["Algoritmo de", "codificación"], "blue", ""),
        (["Estimulación", "HD-MEA"], "blue", ""),
        (["Respuesta de la", "red neuronal"], "violet", ""),
        (["Spike", "sorting"], "red", ""),
        (["Decodifi-", "cación"], "red", ""),
        (["¿Cumple", "criterios?"], "ink", "rombo"),
        (["Ajuste", "adaptativo"], "blue", "guion"),
    ]
    n = len(nodos)
    pos = []
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * i / n
        pos.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    s = [f'<svg class="bucle" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="Diagrama de flujo del bucle cerrado">',
         '<defs>' + "".join(
             f'<marker id="fl-{k}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
             f'<path d="M0,0 L10,5 L0,10 z" fill="{v}"/></marker>' for k, v in COL.items()) + '</defs>']
    # anillo y flechas en los puntos medios
    circ = f"M{cx},{cy - R} a{R},{R} 0 1,1 -0.01,0"
    s.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#1f4a6e" stroke-width="3" stroke-dasharray="2 3"/>')
    for i in range(n):
        a = -math.pi / 2 + 2 * math.pi * (i + 0.5) / n
        x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        t = a + math.pi / 2
        col = COL["blue"] if i == 5 else COL["muted"]
        s.append(f'<path d="M{x - 5 * math.cos(t):.1f},{y - 5 * math.sin(t):.1f} L{x + 5 * math.cos(t):.1f},{y + 5 * math.sin(t):.1f}" '
                 f'stroke="{col}" stroke-width="2.4" marker-end="url(#fl-{"blue" if i == 5 else "muted"})"/>')
    # pulsos animados que recorren el bucle
    for k, c in enumerate(["blue", "violet", "red"]):
        s.append(f'<circle r="4.2" fill="{COL[c]}" opacity="0.9"><animateMotion dur="7s" begin="{-k * 2.33:.2f}s" '
                 f'repeatCount="indefinite" path="{circ}"/></circle>')
    # rótulo central
    s.append(f'<text x="{cx}" y="{cy - 6}" text-anchor="middle" class="b-cen">Bucle</text>'
             f'<text x="{cx}" y="{cy + 12}" text-anchor="middle" class="b-cen">cerrado</text>')
    # etiqueta "No" en el arco decisión → ajuste
    a = -math.pi / 2 + 2 * math.pi * 5.5 / n
    s.append(f'<text x="{cx + (R - 20) * math.cos(a):.1f}" y="{cy + (R - 20) * math.sin(a) + 3:.1f}" text-anchor="middle" class="b-no">No</text>')
    # nodos
    for i, ((l1, l2), c, est) in enumerate(nodos):
        x, y = pos[i]
        w, h = 86, 30
        col = COL[c]
        if est == "rombo":
            s.append(f'<polygon points="{x},{y - 22} {x + 48},{y} {x},{y + 22} {x - 48},{y}" fill="{NODO}" stroke="{col}" stroke-width="2"/>')
        else:
            dash = ' stroke-dasharray="4 3"' if est == "guion" else ""
            s.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w}" height="{h}" rx="2" fill="{NODO}" stroke="{col}" stroke-width="1.6"{dash}/>')
            s.append(f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="5" height="{h}" rx="1" fill="{col}"/>')
        s.append(f'<text x="{x + (0 if est == "rombo" else 3):.1f}" y="{y - 2.5:.1f}" text-anchor="middle" class="b-n">{l1}</text>'
                 f'<text x="{x + (0 if est == "rombo" else 3):.1f}" y="{y + 9:.1f}" text-anchor="middle" class="b-n">{l2}</text>')
    # entrada de datos
    x0, y0 = pos[0]
    s.append(f'<rect x="2" y="{y0 - 13}" width="58" height="26" rx="2" fill="#0f3550" stroke="{COL["ink"]}" stroke-width="1.4"/>'
             f'<text x="31" y="{y0 - 1.5}" text-anchor="middle" class="b-w">Entrada</text>'
             f'<text x="31" y="{y0 + 8.5}" text-anchor="middle" class="b-w">de datos</text>'
             f'<path d="M60,{y0} L{x0 - 45},{y0}" stroke="{COL["ink"]}" stroke-width="2.2" marker-end="url(#fl-ink)"/>')
    # Sí → salida y métricas → supervisión
    xd, yd = pos[5]
    s.append(f'<path d="M{xd},{yd + 22} L{xd},{252}" stroke="{COL["ink"]}" stroke-width="2.2" marker-end="url(#fl-ink)"/>'
             f'<text x="{xd - 6}" y="{yd + 40}" text-anchor="end" class="b-si">Sí</text>')
    s.append(f'<rect x="{xd - 48}" y="254" width="96" height="30" rx="2" fill="#0d2238" stroke="{COL["ink"]}" stroke-width="1.6"/>'
             f'<text x="{xd}" y="266.5" text-anchor="middle" class="b-n">Salida y</text>'
             f'<text x="{xd}" y="278" text-anchor="middle" class="b-n">métricas</text>')
    sx = xd + 48
    s.append(f'<path d="M{sx},269 L{150},269" stroke="{COL["orange"]}" stroke-width="2.4" marker-end="url(#fl-orange)"/>')
    s.append(f'<rect x="152" y="240" width="146" height="58" rx="2" fill="#2a1806" stroke="{COL["orange"]}" stroke-width="1.8"/>'
             f'<text x="225" y="256" text-anchor="middle" class="b-o">Supervisión del investigador</text>')
    for k, (t, xx) in enumerate([("Valida", 175), ("Descarta cultivo", 245), ("Redefine protocolo", 225)]):
        yy = 263 if k < 2 else 280
        w = len(t) * 4.6 + 10
        s.append(f'<rect x="{xx - w / 2:.1f}" y="{yy}" width="{w:.1f}" height="13" rx="1.5" fill="{NODO}" stroke="{COL["orange"]}" stroke-width="1"/>'
                 f'<text x="{xx}" y="{yy + 9.4}" text-anchor="middle" class="b-c">{t}</text>')
    s.append("</svg>")
    return "".join(s)
