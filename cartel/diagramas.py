"""Diagramas e íconos en SVG generados con Python."""
import math
import random

# Gama única verde aqua: las categorías se distinguen por tono (claro → oscuro) y por su etiqueta.
COL = {"blue": "#14b8a6",    # estímulo (aqua medio)
       "red": "#0f766e",     # registro (aqua oscuro)
       "violet": "#2dd4bf",  # tejido vivo (aqua claro)
       "green": "#5eead4",   # soporte vital (aqua muy claro)
       "orange": "#134e4a",  # decisión humana (aqua profundo)
       "ink": "#042f2e", "muted": "#4f7a76"}
NODO = "#ffffff"   # relleno de los nodos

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
    """Figura 2: el bucle cerrado en seis pasos, con la supervisión humana."""
    W, H = 300, 250
    C = COL
    defs = "".join(f'<marker id="fl-{k}" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5" markerHeight="5" orient="auto">'
                   f'<path d="M0,0 L10,5 L0,10 z" fill="{v}"/></marker>' for k, v in C.items())
    s = [f'<svg class="bucle" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="Diagrama del bucle cerrado en seis pasos"><defs>{defs}</defs>']

    def nodo(n, x, y, l1, l2, col, w=112, h=36):
        s.append(f'<rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" fill="{NODO}" stroke="{C[col]}" stroke-width="1.8"/>'
                 f'<rect x="{x - w / 2}" y="{y - h / 2}" width="15" height="{h}" fill="{C[col]}"/>'
                 f'<text x="{x - w / 2 + 7.5}" y="{y + 3.4}" text-anchor="middle" class="b-num">{n}</text>'
                 f'<text x="{x + 7}" y="{y - 2.5}" text-anchor="middle" class="b-n">{l1}</text>'
                 f'<text x="{x + 7}" y="{y + 9.5}" text-anchor="middle" class="b-n">{l2}</text>')

    def flecha(d, col, ancho=2):
        s.append(f'<path d="{d}" fill="none" stroke="{C[col]}" stroke-width="{ancho}" marker-end="url(#fl-{col})"/>')

    # trayectoria del pulso animado
    ruta = "M65,62 L235,62 L235,152 L65,152 L150,107 L235,62"
    s.append(f'<path d="{ruta}" fill="none" stroke="#ccfbf1" stroke-width="7" stroke-linejoin="round" opacity=".55"/>')
    flecha("M121,62 L177,62", "blue")
    flecha("M235,80 L235,132", "violet")
    flecha("M179,152 L123,152", "red")
    flecha("M98,134 L114,124", "ink")
    flecha("M186,93 L204,81", "blue", 2.4)
    s.append('<text x="206" y="100" class="b-r">retroalimentación</text>')
    nodo(2, 65, 62, "Codificación", "en pulsos", "blue")
    nodo(3, 235, 62, "Estimulación", "HD-MEA", "blue")
    nodo(4, 235, 152, "Red neuronal", "viva", "violet")
    nodo(5, 65, 152, "Registro y", "decodificación", "red")
    s.append(f'<polygon points="150,80 208,107 150,134 92,107" fill="{NODO}" stroke="{C["ink"]}" stroke-width="1.8"/>'
             '<text x="150" y="104" text-anchor="middle" class="b-n">6 ¿Acierto?</text>'
             '<text x="150" y="115" text-anchor="middle" class="b-s">frente a etiqueta</text>')
    # entrada y salida
    s.append(f'<rect x="20" y="4" width="90" height="22" fill="{C["ink"]}"/>'
             '<text x="65" y="19" text-anchor="middle" class="b-w">1 Datos con deriva</text>')
    flecha("M65,26 L65,42", "ink")
    flecha("M65,170 L65,188", "ink")
    s.append(f'<rect x="8" y="190" width="114" height="22" fill="#effcf9" stroke="{C["ink"]}" stroke-width="1.4"/>'
             '<text x="65" y="205" text-anchor="middle" class="b-n">Salida y métricas</text>')
    # supervisión humana
    s.append(f'<path d="M122,201 L138,201" stroke="{C["orange"]}" stroke-width="2" stroke-dasharray="4 3" marker-end="url(#fl-orange)"/>')
    s.append(f'<rect x="140" y="182" width="156" height="64" fill="#effcf9" stroke="{C["orange"]}" stroke-width="1.8"/>'
             '<text x="218" y="198" text-anchor="middle" class="b-o">Supervisión humana</text>')
    for (t, x, y) in [("Valida", 165, 205), ("Descarta cultivo", 233, 205), ("Redefine protocolo", 218, 225)]:
        w = len(t) * 4.7 + 10
        s.append(f'<rect x="{x - w / 2:.1f}" y="{y}" width="{w:.1f}" height="14" fill="#fff" stroke="{C["orange"]}" stroke-width="1"/>'
                 f'<text x="{x}" y="{y + 10}" text-anchor="middle" class="b-c">{t}</text>')
    s.append(f'<path d="M260,182 L248,171" stroke="{C["orange"]}" stroke-width="1.6" stroke-dasharray="4 3" marker-end="url(#fl-orange)"/>')
    # pulsos animados
    for k, c in enumerate(["blue", "violet", "red"]):
        s.append(f'<circle class="pulso" r="4.5" fill="{C[c]}"><animateMotion dur="6s" begin="{-k * 2:.1f}s" repeatCount="indefinite" path="{ruta}"/></circle>')
    s.append("</svg>")
    return "".join(s)
