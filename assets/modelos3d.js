/* Modelos 3D interactivos del cartel — motor ligero en Canvas 2D, sin dependencias.
   Arrastrar: girar · Rueda / pellizco: acercar · Doble clic: restablecer.
   Colores semánticos: azul = estímulo, rojo = registro, verde = soporte vital,
   naranja = decisión del investigador, violeta = tejido neuronal vivo. */
(function () {
  "use strict";
  const C = {
    blue: "#1f63d6", red: "#d63a3a", green: "#1f9d5a", orange: "#ef8a17", violet: "#8b46c9",
    ink: "#14213d", gold: "#e3c46b", chip: "#252d40", cmos: "#9aa5b6", white: "#ffffff"
  };

  /* ---------------------------------------------------------------- tema HUD (holograma sobre pantalla oscura) */
  let HUD = false, MONO = false, FONT = 'Arial, "Liberation Sans", Helvetica, sans-serif';
  const HUDMAP = { "#252d40": "#2f6a99", "#2c3448": "#163a5c", "#2a3245": "#163a5c", "#9aa5b6": "#3f6f96", "#c7ced9": "#123553",
    "#b0b8c6": "#2a5d86", "#14213d": "#9fdcff", "#0d0f14": "#06182a", "#1b2740": "#06182a", "#2f5f4f": "#1b5a48", "#3d7562": "#123f33",
    "#5b6b86": "#5f87a8", "#8796b0": "#2b4f72", "#d9cdb3": "#2d5578", "#efe6d2": "#12324f", "#f6b469": "#7a4d10", "#fff1df": "#2a1806",
    "#1f63d6": "#3d8bff", "#d63a3a": "#ff5a67", "#1f9d5a": "#39e58c", "#ef8a17": "#ffad33", "#8b46c9": "#9b5cf0", "#e3c46b": "#ffd76a",
    "#b9a35a": "#e8c35a", "#ffffff": "#d8f1ff", "#5c4a2a": "#c79a4a", "#a89870": "#5f87a8", "#b9ad90": "#5f87a8" };
  // Tema de una sola gama (verde aqua): colores semánticos fijos y el resto convertido por luminosidad.
  let AQUA = false;
  const AQUASEM = { "#1f63d6": "#14b8a6", "#d63a3a": "#0f766e", "#8b46c9": "#2dd4bf", "#1f9d5a": "#5eead4", "#ef8a17": "#134e4a",
                    "#14213d": "#042f2e", "#e3c46b": "#99f6e4", "#b9a35a": "#5eead4", "#ffffff": "#ffffff", "#fff7c2": "#ccfbf1",
                    "#f1e4ff": "#ccfbf1", "#ffd6ea": "#ccfbf1", "#e7a6c9": "#2dd4bf", "#f5c518": "#14b8a6", "#d6713a": "#0f766e",
                    "#bdf0d3": "#ccfbf1", "#e9fff2": "#f0fdfa", "#7fd1ff": "#5eead4", "#e8eef8": "#ccfbf1", "#f1df9a": "#99f6e4", "#f3e3a6": "#ccfbf1" };
  const RAMPA = [[4, 47, 46], [19, 78, 74], [15, 118, 110], [13, 148, 136], [20, 184, 166], [94, 234, 212], [204, 251, 241], [240, 253, 250]];
  function aqua(c) {
    if (AQUASEM[c]) return AQUASEM[c];
    if (!/^#[0-9a-f]{6}$/i.test(c)) return c;
    const n = parseInt(c.slice(1), 16), r = n >> 16 & 255, g = n >> 8 & 255, b = n & 255;
    const L = (0.2126 * r + 0.7152 * g + 0.0722 * b) / 255, x = L * (RAMPA.length - 1), i = Math.min(RAMPA.length - 2, Math.floor(x)), f = x - i;
    const m = RAMPA[i].map((v, k) => Math.round(v + (RAMPA[i + 1][k] - v) * f));
    return "#" + m.map(v => v.toString(16).padStart(2, "0")).join("");
  }
  const hc = c => (HUD && HUDMAP[c]) || (AQUA ? aqua(c) : c);
  const legible = c => { const n = parseInt(c.slice(1), 16); const L = (0.2126 * (n >> 16 & 255) + 0.7152 * (n >> 8 & 255) + 0.0722 * (n & 255)) / 255; return L > 0.55 ? "#0f766e" : c; };

  /* ---------------------------------------------------------------- utilidades */
  function hexRgb(h) { const n = parseInt(h.slice(1), 16); return [n >> 16 & 255, n >> 8 & 255, n & 255]; }
  function shade(hex, k, a) {
    hex = hc(hex); const [r, g, b] = hexRgb(hex);
    const f = v => Math.max(0, Math.min(255, Math.round(v * k)));
    return a === undefined ? `rgb(${f(r)},${f(g)},${f(b)})` : `rgba(${f(r)},${f(g)},${f(b)},${a})`;
  }
  function rng(seed) { let s = seed >>> 0; return () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296); }
  const lerp = (a, b, t) => a + (b - a) * t;

  /* ---------------------------------------------------------------- primitivas */
  let LAYER = 0; const layer = n => { LAYER = n; };
  // Cada modelo devuelve, por fotograma, una lista de elementos: caras, líneas, puntos, textos y etiquetas.
  function box(out, cx, cy, cz, w, h, d, color, o = {}) {
    const x0 = cx - w / 2, x1 = cx + w / 2, y0 = cy - h / 2, y1 = cy + h / 2, z0 = cz - d / 2, z1 = cz + d / 2;
    const P = [[x0, y0, z0], [x1, y0, z0], [x1, y1, z0], [x0, y1, z0], [x0, y0, z1], [x1, y0, z1], [x1, y1, z1], [x0, y1, z1]];
    const F = [[3, 2, 6, 7], [0, 4, 5, 1], [0, 1, 2, 3], [5, 4, 7, 6], [1, 5, 6, 2], [4, 0, 3, 7]];
    const topColor = o.top || color;
    F.forEach((f, i) => out.push({ t: "f", p: f.map(k => P[k]), c: i === 0 ? topColor : color, a: o.alpha ?? 1, s: o.stroke, cull: o.alpha === undefined || o.alpha >= 1, ly: LAYER }));
  }
  function quadY(out, cx, y, cz, w, d, color, o = {}) { // cuadro horizontal (mirando hacia arriba)
    out.push({ t: "f", p: [[cx - w / 2, y, cz + d / 2], [cx + w / 2, y, cz + d / 2], [cx + w / 2, y, cz - d / 2], [cx - w / 2, y, cz - d / 2]], c: color, a: o.alpha ?? 1, s: o.stroke, flat: true, bias: o.bias || 0, ly: LAYER });
  }
  function sphere(out, cx, cy, cz, r, color, o = {}) {
    const la = o.lat || 10, lo = o.lon || 18;
    for (let i = 0; i < la; i++) {
      const a0 = -Math.PI / 2 + Math.PI * i / la, a1 = -Math.PI / 2 + Math.PI * (i + 1) / la;
      for (let j = 0; j < lo; j++) {
        const b0 = 2 * Math.PI * j / lo, b1 = 2 * Math.PI * (j + 1) / lo;
        const p = (a, b) => [cx + r * Math.cos(a) * Math.cos(b), cy + r * Math.sin(a), cz + r * Math.cos(a) * Math.sin(b)];
        out.push({ t: "f", p: [p(a0, b0), p(a0, b1), p(a1, b1), p(a1, b0)], c: color, a: o.alpha ?? 1, cull: true, soft: true, ly: LAYER });
      }
    }
  }
  function cylinder(out, cx, y0, cz, r0, r1, h, color, n = 16, o = {}) {
    for (let j = 0; j < n; j++) {
      const b0 = 2 * Math.PI * j / n, b1 = 2 * Math.PI * (j + 1) / n;
      out.push({ t: "f", p: [[cx + r0 * Math.cos(b0), y0, cz + r0 * Math.sin(b0)], [cx + r0 * Math.cos(b1), y0, cz + r0 * Math.sin(b1)],
        [cx + r1 * Math.cos(b1), y0 + h, cz + r1 * Math.sin(b1)], [cx + r1 * Math.cos(b0), y0 + h, cz + r1 * Math.sin(b0)]], c: color, a: o.alpha ?? 1, cull: true, soft: true, ly: LAYER });
    }
    const cap = [];
    for (let j = n - 1; j >= 0; j--) { const b = 2 * Math.PI * j / n; cap.push([cx + r1 * Math.cos(b), y0 + h, cz + r1 * Math.sin(b)]); }
    out.push({ t: "f", p: cap, c: color, a: o.alpha ?? 1, cull: true, ly: LAYER });
  }
  function line(out, a, b, color, w = 1.5, o = {}) { out.push({ t: "l", a, b, c: color, w, dash: o.dash, al: o.alpha ?? 1, ly: LAYER }); }
  function poly(out, pts, color, w, o = {}) { for (let i = 0; i < pts.length - 1; i++) line(out, pts[i], pts[i + 1], color, w, o); }
  function dot(out, p, r, color, o = {}) { out.push({ t: "d", p, r, c: color, glow: o.glow, al: o.alpha ?? 1, ly: LAYER }); }
  function text(out, p, s, color, size = 1, o = {}) { out.push({ t: "x", p, s, c: color, size, bold: o.bold, bg: o.bg, ly: LAYER + 0.5 }); }
  function label(out, n, p, lines, color) { out.push({ t: "L", n, p, lines, c: color }); }
  function arrowFlow(out, a, b, color, t, n = 4, r = 4.5, speed = 0.5) { // partículas que viajan de a a b
    line(out, a, b, color, 1.2, { alpha: 0.35, dash: [4, 4] });
    for (let i = 0; i < n; i++) {
      const u = (t * speed + i / n) % 1;
      dot(out, [lerp(a[0], b[0], u), lerp(a[1], b[1], u), lerp(a[2], b[2], u)], r, color, { glow: true });
    }
  }
  function along(pts, u) { // punto a lo largo de una polilínea (0..1)
    let L = 0; const seg = [];
    for (let i = 0; i < pts.length - 1; i++) { const d = Math.hypot(pts[i + 1][0] - pts[i][0], pts[i + 1][1] - pts[i][1], pts[i + 1][2] - pts[i][2]); seg.push(d); L += d; }
    let s = u * L;
    for (let i = 0; i < seg.length; i++) {
      if (s <= seg[i]) { const k = s / seg[i]; return [lerp(pts[i][0], pts[i + 1][0], k), lerp(pts[i][1], pts[i + 1][1], k), lerp(pts[i][2], pts[i + 1][2], k)]; }
      s -= seg[i];
    }
    return pts[pts.length - 1];
  }
  function neuronNet(seed, n, gen) { // red de "neuronas" fija (posiciones y conexiones)
    const r = rng(seed), P = [];
    for (let i = 0; i < n; i++) P.push(gen(r));
    const E = [];
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) {
      const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1], P[i][2] - P[j][2]);
      if (d < 34 && r() < 0.55) E.push([i, j]);
    }
    const phase = P.map(() => r());
    return { P, E, phase };
  }
  function drawNet(out, net, t, colLine, colDot, off = [0, 0, 0], rate = 0.7) {
    const Q = net.P.map(p => [p[0] + off[0], p[1] + off[1], p[2] + off[2]]);
    net.E.forEach(([i, j]) => line(out, Q[i], Q[j], colLine, 0.9, { alpha: 0.75 }));
    Q.forEach((q, i) => {
      const f = ((t * rate + net.phase[i]) % 1);
      const fire = f < 0.08;
      dot(out, q, fire ? 3.6 : 2.2, fire ? "#fff7c2" : colDot, { glow: fire });
    });
  }

  /* ---------------------------------------------------------------- modelos */
  const ORG = neuronNet(11, 46, r => { // puntos sobre la superficie del organoide (radio unitario)
    const u = r() * 2 - 1, th = r() * Math.PI * 2, s = Math.sqrt(1 - u * u);
    return [s * Math.cos(th), u, s * Math.sin(th)];
  });
  const DISH = neuronNet(5, 120, r => [(r() - 0.5) * 190, 0, (r() - 0.5) * 190]);
  const BRW = neuronNet(23, 40, r => { const u = r() * 2 - 1, th = r() * Math.PI * 2, s = Math.sqrt(1 - u * u); return [s * Math.cos(th), u, s * Math.sin(th)]; });

  function organoid(out, cx, cy, cz, R, t, net) {
    sphere(out, cx, cy, cz, R, C.violet, { lat: 12, lon: 20 });
    // conexiones y disparos sobre la superficie (ligeramente por fuera para que se vean)
    const Q = net.P.map(p => [cx + p[0] * R * 1.015, cy + p[1] * R * 1.015, cz + p[2] * R * 1.015]);
    net.E.forEach(([i, j]) => {
      const d = Math.hypot(net.P[i][0] - net.P[j][0], net.P[i][1] - net.P[j][1], net.P[i][2] - net.P[j][2]);
      if (d < 0.75) line(out, Q[i], Q[j], "#f1e4ff", 0.8, { alpha: 0.8 });
    });
    Q.forEach((q, i) => {
      const f = (t * 0.8 + net.phase[i]) % 1, fire = f < 0.07;
      dot(out, q, fire ? 4 : 2, fire ? "#fff6b8" : "#ffffff", { glow: fire, alpha: 0.95 });
    });
  }

  function electrodeGrid(out, cx, y, cz, n, pitch, sz, color) {
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++)
      quadY(out, cx + (i - (n - 1) / 2) * pitch, y + 0.6, cz + (j - (n - 1) / 2) * pitch, sz, sz, color, { bias: -1 });
  }

  const MODELS = {
    /* ---------- Propuesta híbrida: vista explosionada de 5 capas ---------- */
    propuesta: {
      title: "Propuesta híbrida · modelo conceptual",
      size: 720, center: [0, 285, 0], centerAt: e => [0, 150 + 140 * e, 0], sizeAt: e => 560 + 160 * e,
      build(t, e) {
        const o = [];
        const yMEA = 14 + e * 100, orgR = 62, orgY = yMEA + orgR + 12 + e * 60;
        const chB = lerp(yMEA, orgY + orgR + 35, e), chH = 150, guiY = chB + chH + 30 + e * 70;
        // 1. Substrato CMOS + microfluídica
        layer(0); box(o, 0, -11, 0, 330, 22, 330, C.cmos, { top: "#c7ced9" });
        for (let k = -4; k <= 4; k++) {
          line(o, [k * 36, 0.5, -160], [k * 36, 0.5, 160], "#b0b8c6", 0.6);
          line(o, [-160, 0.5, k * 36], [160, 0.5, k * 36], "#b0b8c6", 0.6);
        }
        const ch = [[-165, 1, -90], [100, 1, -90], [120, 1, -70], [120, 1, -30], [100, 1, -10], [-100, 1, -10], [-120, 1, 10], [-120, 1, 50], [-100, 1, 70], [165, 1, 70]];
        poly(o, ch, C.green, 9); poly(o, ch, "#bdf0d3", 2.5);
        for (let i = 0; i < 9; i++) dot(o, along(ch, (t * 0.12 + i / 9) % 1), 4.2, "#e9fff2", { glow: true });
        // 2. HD-MEA 3D
        layer(1); box(o, 0, yMEA - 6, 0, 250, 12, 250, C.chip, { top: "#2c3448" });
        electrodeGrid(o, 0, yMEA, 0, 13, 16, 6.5, C.gold);
        for (let i = -2; i <= 2; i++) for (let j = -2; j <= 2; j++) if ((i + j) % 2 === 0)
          line(o, [i * 32, yMEA, j * 32], [i * 32, yMEA + 13, j * 32], "#f1df9a", 2.2);
        // estímulo (azul, sube) y registro (rojo, baja)
        layer(2);
        for (const x of [-34, -18]) arrowFlow(o, [x, yMEA + 4, 8], [x * 0.6, orgY - orgR * 0.8, 8], C.blue, t, 3, 4.6, 0.55);
        for (const x of [18, 34]) arrowFlow(o, [x * 0.6, orgY - orgR * 0.8, -8], [x, yMEA + 4, -8], C.red, t + 0.3, 3, 4.6, 0.55);
        // 3. Organoide neuronal vivo 3D
        layer(3); organoid(o, 0, orgY, 0, orgR, t, ORG);
        // 4. Biocámara de aislamiento ambiental (translúcida)
        layer(4); box(o, 0, chB + chH / 2, 0, 236, chH, 236, C.green, { alpha: 0.10, stroke: C.green });
        const tin = [[-118, chB + 50, 60], [-210, chB + 50, 60]], tout = [[118, chB + 50, -60], [210, chB + 50, -60]];
        line(o, tin[1], tin[0], C.green, 7); line(o, tout[0], tout[1], C.green, 7);
        for (let i = 0; i < 3; i++) { dot(o, along([tin[1], tin[0]], (t * 0.5 + i / 3) % 1), 3.6, "#e9fff2", { glow: true }); dot(o, along([tout[0], tout[1]], (t * 0.5 + i / 3) % 1), 3.6, "#e9fff2", { glow: true }); }
        text(o, [-50, chB + chH + 2, -30], "T", C.green, 0.9, { bold: true, bg: "#ffffff" });
        text(o, [0, chB + chH + 2, -30], "CO₂", C.green, 0.9, { bold: true, bg: "#ffffff" });
        text(o, [50, chB + chH + 2, -30], "pH", C.green, 0.9, { bold: true, bg: "#ffffff" });
        // 5. GUI de software + panel del investigador
        layer(5); box(o, 0, guiY, 0, 300, 5, 210, "#f6b469", { top: "#fff1df", alpha: 0.96, stroke: C.orange });
        const r = rng(Math.floor(t * 6));
        for (let row = 0; row < 7; row++) for (let k = 0; k < 10; k++) {
          const x = -135 + r() * 120, z = -85 + row * 14;
          line(o, [x, guiY + 3, z - 4], [x, guiY + 3, z + 4], C.ink, 1.2);
        }
        const wv = []; for (let i = 0; i <= 30; i++) { const x = 15 + i * 4; wv.push([x, guiY + 3, -60 + 18 * Math.sin(i * 0.9 + t * 4) * Math.exp(-(((i - 15) / 7) ** 2))]); }
        poly(o, wv, C.red, 1.8);
        for (let k = 0; k < 3; k++) { const z = 20 + k * 24; line(o, [20, guiY + 3, z], [130, guiY + 3, z], C.orange, 2.5); dot(o, [40 + 30 * k + 20 * Math.sin(t + k), guiY + 3, z], 5, C.orange); }
        // investigador
        cylinder(o, -215, guiY - 50, 40, 22, 8, 45, C.orange, 14);
        sphere(o, -215, guiY + 8, 40, 13, C.orange, { lat: 8, lon: 12 });
        line(o, [-200, guiY - 10, 40], [-150, guiY + 2, 20], C.orange, 1.5, { dash: [5, 4] });
        // guías de explosión
        layer(-1);
        if (e > 0.05) for (const [x, z] of [[-125, 125], [125, 125], [125, -125]]) line(o, [x, 0, z], [x, guiY, z], "#9aa6ba", 0.8, { dash: [3, 5], alpha: e });
        label(o, 1, [150, -6, 150], ["Substrato CMOS", "y microfluídica"], C.ink);
        label(o, 2, [118, yMEA, 118], ["HD-MEA 3D", "estimulación / registro"], C.blue);
        label(o, 3, [orgR * 0.7, orgY + orgR * 0.4, orgR * 0.5], ["Organoide neuronal", "vivo 3D (núcleo)"], C.violet);
        label(o, 4, [118, chB + chH * 0.7, 118], ["Biocámara: perfusión,", "T, CO₂, pH"], C.green);
        label(o, 5, [150, guiY, 100], ["GUI de software y", "panel del investigador"], C.orange);
        return o;
      }
    },

    /* ---------- DishBrain (Kagan et al., 2022) ---------- */
    dishbrain: {
      title: "DishBrain · Kagan et al. (2022)",
      size: 560, center: [0, 110, 0],
      build(t) {
        const o = [];
        layer(0); box(o, 0, -10, 0, 330, 20, 330, "#2f5f4f", { top: "#3d7562" });          // placa del chip
        box(o, 0, 4, 0, 220, 8, 220, C.chip, { top: "#2a3245" });                 // área de sensores HD-MEA
        electrodeGrid(o, 0, 8, 0, 18, 11.5, 3.6, "#b9a35a");
        // regiones definidas en el chip
        layer(1);
        quadY(o, 0, 9.2, -70, 200, 34, "#f5c518", { alpha: 0.28, stroke: "#c99a00" });   // sensorial (8 electrodos)
        quadY(o, -55, 9.2, 50, 90, 70, C.red, { alpha: 0.22, stroke: C.red });            // motora 1
        quadY(o, 55, 9.2, 50, 90, 70, "#d6713a", { alpha: 0.22, stroke: "#d6713a" });     // motora 2
        drawNet(o, DISH, t, "#e7a6c9", "#ffd6ea", [0, 10.5, 0], 0.9);
        // pantalla de Pong flotante
        layer(3);
        const sy = 230;
        box(o, 0, sy, 0, 230, 6, 160, "#0d0f14", { top: "#0d0f14", stroke: "#3a4257" });
        const bx = -95 + 190 * Math.abs(((t * 0.35) % 2) - 1), bz = -65 + 130 * Math.abs(((t * 0.52) % 2) - 1);
        const pz = Math.max(-55, Math.min(55, bz * 0.9));
        line(o, [-100, sy + 4, pz - 22], [-100, sy + 4, pz + 22], "#ffffff", 5);
        dot(o, [bx, sy + 4, bz], 5.5, "#ffffff", { glow: true });
        // entrada (posición de la pelota → estimulación sensorial) y salida (motoras → paleta)
        layer(2);
        arrowFlow(o, [-40, sy - 4, -40], [-40, 12, -70], C.blue, t, 4, 4.4, 0.6);
        arrowFlow(o, [40, sy - 4, -40], [40, 12, -70], C.blue, t + 0.5, 4, 4.4, 0.6);
        arrowFlow(o, [-55, 12, 50], [-80, sy - 4, 10], C.red, t + 0.2, 4, 4.4, 0.6);
        arrowFlow(o, [55, 12, 50], [-60, sy - 4, 30], C.red, t + 0.7, 4, 4.4, 0.6);
        label(o, 1, [90, 12, 90], ["Cultivo 2D: neuronas de", "ratón o de iPSC humanas"], C.violet);
        label(o, 2, [160, -4, 160], ["HD-MEA", "(MaxOne, Maxwell Biosystems)"], C.ink);
        label(o, 3, [100, 12, -70], ["Área sensorial (8 electrodos):", "posición de la pelota"], C.blue);
        label(o, 4, [-55, 12, 70], ["Regiones motoras 1 y 2:", "mueven la paleta"], C.red);
        label(o, 5, [115, sy, 0], ["Pong simulado: retroalimentación", "predecible al golpear, aleatoria al fallar"], C.ink);
        return o;
      }
    },

    /* ---------- Brainoware (Cai et al., 2023) — esquema propio ---------- */
    brainoware: {
      title: "Brainoware · Cai et al. (2023) · esquema propio",
      size: 640, center: [20, 100, 0],
      build(t) {
        const o = [];
        layer(0); box(o, 0, -8, 0, 260, 16, 260, C.chip, { top: "#2c3448" });
        electrodeGrid(o, 0, 0, 0, 12, 18, 6, C.gold);
        layer(1); organoid(o, 0, 82, 0, 80, t, BRW);
        // entrada: señal (p. ej., voz) codificada como estimulación
        layer(2);
        const wv = []; for (let i = 0; i <= 40; i++) wv.push([-300 + i * 2.6, 120 + 26 * Math.sin(i * 0.8 + t * 5) * Math.sin(i * 0.16), 0]);
        poly(o, wv, C.blue, 2.4);
        arrowFlow(o, [-190, 120, 0], [-70, 40, 30], C.blue, t, 4, 4.6, 0.6);
        arrowFlow(o, [-190, 120, 0], [-60, 8, -40], C.blue, t + 0.5, 4, 4.6, 0.6);
        // registro → capa de lectura entrenada (artificial) → salida
        arrowFlow(o, [60, 8, 40], [185, 165, 0], C.red, t + 0.2, 4, 4.6, 0.6);
        arrowFlow(o, [70, 40, -30], [185, 165, 0], C.red, t + 0.6, 4, 4.6, 0.6);
        layer(3); box(o, 220, 170, 0, 64, 64, 64, "#5b6b86", { top: "#8796b0" });
        for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) dot(o, [253, 148 + i * 22, -22 + j * 22], 3.2, "#e8eef8");
        arrowFlow(o, [254, 170, 0], [330, 230, 0], C.ink, t, 3, 4, 0.5);
        label(o, 1, [56, 120, 40], ["Organoide cerebral 3D humano", "= reservorio (no se entrena)"], C.violet);
        label(o, 2, [130, -6, 130], ["HD-MEA: estimula y registra"], C.ink);
        label(o, 3, [-260, 150, 0], ["Entrada (p. ej., voz)", "→ estimulación"], C.blue);
        label(o, 4, [220, 202, 0], ["Capa de lectura entrenada", "(artificial)"], "#5b6b86");
        label(o, 5, [330, 230, 0], ["Salida: tarea", "(reconocimiento de voz)"], C.ink);
        return o;
      }
    },

    /* ---------- Neuroplatform (Jordan et al., 2024) ---------- */
    neuroplatform: {
      title: "Neuroplatform · Jordan et al. (2024)",
      size: 520, center: [0, 70, 0],
      build(t) {
        const o = [];
        layer(0); box(o, 0, -30, 0, 380, 40, 170, C.green, { alpha: 0.14, stroke: C.green });   // cámara de medio (170 µL)
        const flow = [[-200, -30, 30], [-150, -30, 30], [150, -30, -30], [200, -30, -30]];
        for (let i = 0; i < 10; i++) dot(o, along(flow, (t * 0.18 + i / 10) % 1), 4, C.green, { glow: true });
        line(o, [-260, -30, 30], [-190, -30, 30], C.green, 7); line(o, [190, -30, -30], [260, -30, -30], C.green, 7);
        layer(1); box(o, 0, -6, 0, 380, 8, 170, "#d9cdb3", { top: "#efe6d2", alpha: 0.92, stroke: "#a89870" }); // MEA con membrana
        for (let k = 0; k < 4; k++) {
          const x = -135 + k * 90;
          quadY(o, x, -1.5, 0, 70, 70, "#ffffff", { alpha: 0.55, stroke: "#b9ad90" });
          layer(1); for (let e = 0; e < 8; e++) { const z = -24 + (e % 4) * 16, xx = x + (e < 4 ? -9 : 9); line(o, [xx, -1, z], [xx + (e < 4 ? -30 : 30), -1, z + 60], "#5c4a2a", 1); quadY(o, xx, -0.8, z, 5, 5, C.gold); }
          layer(2); organoid(o, x, 30, 0, 30, t + k * 0.37, ORG); layer(3);
          arrowFlow(o, [x - 6, 0, 10], [x - 6, 12, 10], C.blue, t + k * 0.2, 2, 3, 0.8);
          arrowFlow(o, [x + 6, 12, -10], [x + 6, 0, -10], C.red, t + k * 0.2 + 0.4, 2, 3, 0.8);
        }
        // acceso remoto
        layer(4);
        box(o, 0, 210, -40, 190, 110, 6, "#1b2740", { top: "#1b2740", stroke: "#4c5d80" });
        const sp = []; for (let i = 0; i <= 40; i++) sp.push([-80 + i * 4, 210 + 30 * Math.sin(i * 1.3 + t * 6) * Math.exp(-(((i - 20) / 6) ** 2)), -36]);
        poly(o, sp, "#7fd1ff", 1.6);
        text(o, [0, 248, -36], "API Python · Jupyter", "#ffffff", 0.75, { bold: true });
        line(o, [0, 150, -40], [0, 30, -20], C.orange, 1.6, { dash: [6, 5] });
        dot(o, along([[0, 150, -40], [0, 30, -20]], (t * 0.5) % 1), 4.5, C.orange, { glow: true });
        label(o, 1, [-135, 48, 0], ["Organoides de prosencéfalo", "(≈ 500 µm)"], C.violet);
        label(o, 2, [175, -2, 85], ["MEA: 4 organoides,", "8 electrodos por organoide"], C.ink);
        label(o, 3, [200, -30, -30], ["Interfaz aire-líquido", "+ microfluídica"], C.green);
        label(o, 4, [95, 230, -40], ["Acceso remoto", "para investigadores"], C.orange);
        return o;
      }
    }
  };

  /* ---------------------------------------------------------------- render */
  function render(ctx, W, H, model, cam, t, explode, opts = {}) {
    HUD = !!opts.hud; AQUA = !!opts.aqua; MONO = HUD || !!opts.mono; FONT = MONO ? '"PosterMono", "Anonymous Pro", "Liberation Mono", monospace' : 'Arial, "Liberation Sans", Helvetica, sans-serif';
    LAYER = 0; const items = model.build(t, explode);
    const s = Math.min(W, H * 1.05) / (model.sizeAt ? model.sizeAt(explode) : model.size) * cam.zoom, cx = W / 2 + (opts.dx || 0) * W, cy = H / 2 + (opts.dy || 0) * H;
    const cY = Math.cos(cam.yaw), sY = Math.sin(cam.yaw), cP = Math.cos(cam.pitch), sP = Math.sin(cam.pitch), D = 2600;
    const [mx, my, mz] = model.centerAt ? model.centerAt(explode) : model.center;
    const P = p => {
      const x = p[0] - mx, y = p[1] - my, z = p[2] - mz;
      const x1 = x * cY + z * sY, z1 = -x * sY + z * cY;
      const y2 = y * cP - z1 * sP, z2 = y * sP + z1 * cP;
      const k = D / (D + z2);
      return [cx + x1 * s * k, cy - y2 * s * k, z2, k];
    };
    const rot = v => { const x1 = v[0] * cY + v[2] * sY, z1 = -v[0] * sY + v[2] * cY; return [x1, v[1] * cP - z1 * sP, v[1] * sP + z1 * cP]; };
    const L = (() => { const v = [-0.35, 0.85, -0.4]; const n = Math.hypot(...v); return v.map(a => a / n); })();
    const draw = [], overlay = [];
    for (const it of items) {
      if (it.t === "f") {
        const q = it.p.map(P);
        const a = it.p[0], b = it.p[1], c = it.p[2];
        const u = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], v = [c[0] - a[0], c[1] - a[1], c[2] - a[2]];
        let n = [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
        const nl = Math.hypot(...n) || 1; n = n.map(x => x / nl);
        const nr = rot(n);
        if (it.cull && nr[2] > 0.02) continue;
        const lam = Math.max(0, Math.abs(n[0] * L[0] + n[1] * L[1] + n[2] * L[2]));
        const k = it.flat ? 1 : (it.soft ? 0.62 + 0.55 * lam : 0.7 + 0.38 * lam);
        draw.push({ ly: it.ly, z: q.reduce((m, p) => m + p[2], 0) / q.length + (it.bias || 0), f: () => {
          ctx.beginPath(); q.forEach((p, i) => i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])); ctx.closePath();
          if (HUD && !it.soft) {
            ctx.fillStyle = shade(it.c, k * (it.flat ? 1 : 0.75), it.a >= 1 ? 0.92 : Math.min(0.5, it.a * 1.6)); ctx.fill();
            ctx.strokeStyle = shade(it.s || it.c, 1.6, 0.95); ctx.lineWidth = Math.max(0.7, s * 0.8); ctx.stroke();
          } else {
            ctx.fillStyle = shade(it.c, k, it.a); ctx.fill();
            if (it.s) { ctx.strokeStyle = hc(it.s); ctx.lineWidth = Math.max(0.6, s * 0.9); ctx.globalAlpha = 0.9; ctx.stroke(); ctx.globalAlpha = 1; }
            else if (it.a >= 1 && !it.soft) { ctx.strokeStyle = shade(it.c, k * 0.82); ctx.lineWidth = 0.6; ctx.stroke(); }
            else if (it.soft) { ctx.strokeStyle = shade(it.c, k, it.a); ctx.lineWidth = 0.8; ctx.stroke(); }
          }
        } });
      } else if (it.t === "l") {
        const a = P(it.a), b = P(it.b);
        draw.push({ ly: it.ly, z: (a[2] + b[2]) / 2 - 0.5, f: () => {
          ctx.beginPath(); ctx.moveTo(a[0], a[1]); ctx.lineTo(b[0], b[1]);
          ctx.strokeStyle = hc(it.c); ctx.globalAlpha = it.al; ctx.lineWidth = Math.max(0.5, it.w * s * (a[3] + b[3]) / 2);
          ctx.lineCap = "round"; ctx.setLineDash(it.dash ? it.dash.map(d => d * s) : []); ctx.stroke(); ctx.setLineDash([]); ctx.globalAlpha = 1;
        } });
      } else if (it.t === "d") {
        const p = P(it.p);
        draw.push({ ly: it.ly, z: p[2] - 1, f: () => {
          const r = Math.max(0.8, it.r * s * p[3]);
          if (it.glow) { const g = ctx.createRadialGradient(p[0], p[1], 0, p[0], p[1], r * 2.6); g.addColorStop(0, shade(it.c, 1, 0.55)); g.addColorStop(1, shade(it.c, 1, 0)); ctx.fillStyle = g; ctx.beginPath(); ctx.arc(p[0], p[1], r * 2.6, 0, 7); ctx.fill(); }
          ctx.globalAlpha = it.al; ctx.fillStyle = hc(it.c); ctx.beginPath(); ctx.arc(p[0], p[1], r, 0, 7); ctx.fill(); ctx.globalAlpha = 1;
        } });
      } else if (it.t === "x") {
        const p = P(it.p);
        draw.push({ ly: it.ly, z: p[2] - 2, f: () => {
          const fs = Math.max(8, W * 0.024 * it.size);
          ctx.font = `${it.bold ? "700" : "400"} ${fs}px ${FONT}`; ctx.textAlign = "center"; ctx.textBaseline = "middle";
          if (it.bg) { const w = ctx.measureText(it.s).width + fs * 0.7; ctx.fillStyle = HUD ? "rgba(5,15,30,.9)" : it.bg; ctx.strokeStyle = hc(it.c); ctx.lineWidth = 1.2; roundRect(ctx, p[0] - w / 2, p[1] - fs * 0.65, w, fs * 1.3, fs * 0.6); ctx.fill(); ctx.stroke(); }
          ctx.fillStyle = hc(it.c); ctx.fillText(it.s, p[0], p[1]);
        } });
      } else if (it.t === "L") overlay.push({ ...it, q: P(it.p) });
    }
    draw.sort((a, b) => (a.ly - b.ly) || (b.z - a.z));
    for (const d of draw) d.f();
    if (opts.labels === "numeros") drawBadges(ctx, W, H, overlay, opts);
    else if (opts.labels !== false) drawLabels(ctx, W, H, overlay, opts);
  }

  function roundRect(ctx, x, y, w, h, r) { ctx.beginPath(); ctx.moveTo(x + r, y); ctx.arcTo(x + w, y, x + w, y + h, r); ctx.arcTo(x + w, y + h, x, y + h, r); ctx.arcTo(x, y + h, x, y, r); ctx.arcTo(x, y, x + w, y, r); ctx.closePath(); }

  /* Solo números sobre el modelo (la leyenda va fuera del lienzo): no tapan el dibujo. */
  function drawBadges(ctx, W, H, labels, o = {}) {
    const r = Math.min(Math.max(9, W * 0.018), o.labelMax ? o.labelMax * 0.62 : 99);
    for (const l of labels) {
      const c = hc(l.c), act = o.highlight === l.n, rr = act ? r * 1.35 : r;
      ctx.fillStyle = "#ffffff"; ctx.beginPath(); ctx.arc(l.q[0], l.q[1], rr + Math.max(1.5, r * 0.22), 0, 7); ctx.fill();
      ctx.fillStyle = act ? (AQUA ? "#042f2e" : c) : c; ctx.beginPath(); ctx.arc(l.q[0], l.q[1], rr, 0, 7); ctx.fill();
      if (act) { ctx.strokeStyle = AQUA ? "#042f2e" : c; ctx.lineWidth = Math.max(1.5, r * 0.18); ctx.beginPath(); ctx.arc(l.q[0], l.q[1], rr * 1.9, 0, 7); ctx.stroke(); }
      ctx.fillStyle = act || legible(c) === c ? "#ffffff" : "#042f2e"; ctx.font = `700 ${rr * 1.15}px ${FONT}`;
      ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(String(l.n), l.q[0], l.q[1] + rr * 0.06);
    }
  }

  function drawLabels(ctx, W, H, labels, o = {}) {
    const fs = Math.min(Math.max(9, W * (MONO ? 0.024 : 0.026)), o.labelMax || 1e9), lh = fs * 1.2, badge = fs * 0.78;
    const font = (w, k = 1) => `${w} ${fs * k}px ${FONT}`;
    const items = labels.map(l => {
      const t = l.lines.map((x, i) => MONO && i === 0 ? x.toUpperCase() : x);
      const w = Math.max(...t.map((x, i) => { ctx.font = font(i ? 400 : 700); return ctx.measureText(x).width; }));
      const right = l.q[0] > W * 0.42, h = t.length * lh;
      const x = right ? Math.min(W - w - fs * 0.6, l.q[0] + fs * 2.2) : Math.max(badge * 2.4 + fs * 0.4, l.q[0] - fs * 2.2 - w);
      return { ...l, t, w, h, right, x, y: l.q[1] - h / 2, c: hc(l.c), ct: legible(hc(l.c)) };
    }).sort((a, b) => a.y - b.y);
    for (let it = 0; it < 30; it++) for (let i = 1; i < items.length; i++) {
      const a = items[i - 1], b = items[i];
      const overlapX = !(a.x + a.w < b.x - badge * 2.6 || b.x + b.w < a.x - badge * 2.6);
      if (overlapX && b.y < a.y + a.h + fs * 0.45) { const d = (a.y + a.h + fs * 0.45 - b.y) / 2; a.y -= d; b.y += d; }
    }
    for (const l of items) {
      l.y = Math.max(fs * 0.3, Math.min(H - l.h - fs * 0.2, l.y));
      const bx = l.x - badge * 1.35, by = l.y + lh * 0.5;
      ctx.strokeStyle = l.c; ctx.lineWidth = Math.max(1, fs * 0.07);
      ctx.beginPath(); ctx.moveTo(l.q[0], l.q[1]); ctx.lineTo(l.right ? bx - badge : bx + badge, by); ctx.stroke();
      ctx.fillStyle = l.c; ctx.beginPath(); ctx.arc(l.q[0], l.q[1], fs * 0.16, 0, 7); ctx.fill();
      const px = bx - badge - fs * 0.25, py = l.y - fs * 0.22, pw = l.w + badge * 2.35 + fs * 0.5, ph = l.h + fs * 0.34;
      if (MONO) {
        ctx.fillStyle = HUD ? "rgba(4,12,24,0.86)" : "rgba(255,255,255,0.9)"; ctx.fillRect(px, py, pw, ph);
        ctx.strokeStyle = l.c; ctx.lineWidth = Math.max(1, fs * 0.06); ctx.globalAlpha = 0.7; ctx.strokeRect(px, py, pw, ph); ctx.globalAlpha = 1;
        const k = fs * 0.5; ctx.lineWidth = Math.max(1.5, fs * 0.12);   // esquinas tipo visor
        [[px, py, 1, 1], [px + pw, py, -1, 1], [px, py + ph, 1, -1], [px + pw, py + ph, -1, -1]].forEach(([x, y, dx, dy]) => {
          ctx.beginPath(); ctx.moveTo(x + dx * k, y); ctx.lineTo(x, y); ctx.lineTo(x, y + dy * k); ctx.stroke(); });
        ctx.fillStyle = l.c; ctx.fillRect(bx - badge, by - badge, badge * 2, badge * 2);
      } else {
        ctx.fillStyle = "rgba(255,255,255,0.82)"; roundRect(ctx, px, py, pw, ph, fs * 0.35); ctx.fill();
        ctx.fillStyle = l.c; ctx.beginPath(); ctx.arc(bx, by, badge, 0, 7); ctx.fill();
      }
      ctx.fillStyle = HUD ? "#04101e" : (legible(l.c) !== l.c ? "#042f2e" : "#fff"); ctx.font = font(700, 0.95); ctx.textAlign = "center"; ctx.textBaseline = "middle"; ctx.fillText(String(l.n), bx, by + fs * 0.03);
      ctx.textAlign = "left"; ctx.textBaseline = "top";
      l.t.forEach((x, i) => { ctx.font = font(i ? 400 : 700); ctx.fillStyle = i ? (HUD ? "#cfe9ff" : (AQUA ? "#042f2e" : "#1d2638")) : l.ct; ctx.fillText(x, l.x, l.y + i * lh); });
    }
  }

  /* ---------------------------------------------------------------- visor */
  class Viewer {
    constructor(canvas, modelName, o = {}) {
      this.cv = canvas; this.ctx = canvas.getContext("2d");
      this.o = o; this.set(modelName);
      this.auto = true; this.t = 0; this.last = performance.now(); this.idle = 0; this.explodeAnim = o.explodeAnim !== false;
      this.explode = 1; this.manualExplode = null;
      this.bind(); this.resize();
      new ResizeObserver(() => this.resize()).observe(canvas);
      requestAnimationFrame(n => this.loop(n));
    }
    destruir() { this.muerto = true; }   // detiene el bucle al cerrar una ficha
    set(name) {
      this.name = name; this.model = MODELS[name];
      this.cam = { yaw: this.o.yaw ?? -0.62, pitch: this.o.pitch ?? -0.42, zoom: this.o.zoom ?? 1 };
      this.encuadre = null; this.home = { ...this.cam };
      if (this.onchange) this.onchange(name);
      this.ajustar();
    }
    ajustar() {                      // encuadra el modelo en el lienzo actual, contando toda la rotación
      const W = this.cv.width, H = this.cv.height;
      if (!W || !H || !this.model) return;
      const a = fit(this.name, W, H, { ...this.o, spin: true, margin: this.o.margin ?? 0.92, explode: 1, zoom: 1 });
      this.encuadre = a; this._ar = W / H;
      this.cam.zoom = a.zoom * (this.o.zoom ?? 1); this.home = { ...this.cam };
    }
    resize() {
      const r = this.cv.getBoundingClientRect(), dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      const k = Math.min(1, 2600 / Math.max(1, r.width * dpr, r.height * dpr));   // tope de resolución al hacer zoom
      this.cv.width = Math.max(50, Math.round(r.width * dpr * k)); this.cv.height = Math.max(50, Math.round(r.height * dpr * k));
      const ar = this.cv.width / this.cv.height;
      if (!this._ar || Math.abs(ar - this._ar) > 0.02) this.ajustar();
    }
    bind() {
      const cv = this.cv; let drag = null; const pts = new Map();
      cv.addEventListener("pointerdown", e => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); drag = [e.clientX, e.clientY]; this.idle = 0; this.auto = false; });
      cv.addEventListener("pointermove", e => {
        if (!pts.has(e.pointerId)) return;
        const prev = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
        if (pts.size === 2) { const [a, b] = [...pts.values()]; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (this._pd) this.cam.zoom = Math.max(0.5, Math.min(3, this.cam.zoom * d / this._pd)); this._pd = d; return; }
        const r = cv.getBoundingClientRect();
        this.cam.yaw += (e.clientX - prev[0]) / r.width * 3.2;
        this.cam.pitch = Math.max(-1.35, Math.min(-0.08, this.cam.pitch + (e.clientY - prev[1]) / r.height * 2.2));
        this.idle = 0;
      });
      const up = e => { pts.delete(e.pointerId); this._pd = null; if (!pts.size) drag = null; };
      cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
      cv.addEventListener("wheel", e => { e.preventDefault(); this.cam.zoom = Math.max(0.5, Math.min(3, this.cam.zoom * (e.deltaY < 0 ? 1.08 : 0.93))); this.idle = 0; }, { passive: false });
      cv.addEventListener("dblclick", () => { this.cam = { ...this.home }; this.auto = true; });
    }
    loop(now) {
      const dt = Math.min(0.05, (now - this.last) / 1000); this.last = now; this.t += dt; this.idle += dt;
      if (this.muerto) return;
      if (!this.auto && this.idle > 5) this.auto = true;
      if (this.auto) this.cam.yaw += dt * 0.32;
      this.explode = this.manualExplode ?? (this.explodeAnim ? 0.7 + 0.3 * Math.cos(this.t * 0.45) : 1);
      const { width: W, height: H } = this.cv, ctx = this.ctx;
      ctx.setTransform(1, 0, 0, 1, 0, 0); ctx.clearRect(0, 0, W, H);
      const e = this.encuadre;
      const dpr = Math.min(window.devicePixelRatio || 1, 2.5);
      const o = { labelMax: 15 * dpr, ...this.o, highlight: this.highlight };
      render(ctx, W, H, this.model, this.cam, this.t, this.name === "propuesta" ? this.explode : 1,
             e ? { ...o, dx: e.dx, dy: e.dy } : o);
      requestAnimationFrame(n => this.loop(n));
    }
  }

  /* ------------------------------------------------- encuadre automático
     Dibuja el modelo fuera de pantalla, mide el rectángulo que ocupa de verdad
     (píxeles no transparentes) y devuelve el zoom y el desplazamiento que lo
     hacen llenar el marco. Así no queda espacio muerto alrededor. */
  function _caja(name, W, H, cam, t, explode, o) {
    const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
    const ctx = cv.getContext("2d");
    render(ctx, W, H, MODELS[name], cam, t, explode, o);
    const d = ctx.getImageData(0, 0, W, H).data;
    let x0 = W, y0 = H, x1 = -1, y1 = -1;
    for (let y = 0; y < H; y++) {
      const fila = y * W * 4;
      for (let x = 0; x < W; x++) {
        if (d[fila + x * 4 + 3] > 8) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      }
    }
    return x1 < 0 ? null : [x0, y0, x1, y1];
  }

  function fit(name, ancho, alto, o = {}) {
    const k = 560 / Math.max(ancho, alto);                 // medir en pequeño: el encuadre no depende del tamaño
    const W = Math.max(60, Math.round(ancho * k)), H = Math.max(60, Math.round(alto * k));
    const base = { yaw: o.yaw ?? -0.62, pitch: o.pitch ?? -0.42 };
    const giros = o.spin ? [0, 1, 2, 3, 4, 5, 6, 7].map(i => base.yaw + i * Math.PI / 4) : [base.yaw];
    const margen = o.margin ?? 0.97;
    let zoom = o.zoom ?? 1, dx = o.dx || 0, dy = o.dy || 0;
    for (let paso = 0; paso < 2; paso++) {                  // dos pasadas: las etiquetas no escalan igual que el dibujo
      let x0 = W, y0 = H, x1 = -1, y1 = -1;
      for (const yaw of giros) {
        const c = _caja(name, W, H, { ...base, yaw, zoom }, o.t ?? 2.3, o.explode ?? 1, { ...o, dx, dy });
        if (!c) continue;
        x0 = Math.min(x0, c[0]); y0 = Math.min(y0, c[1]); x1 = Math.max(x1, c[2]); y1 = Math.max(y1, c[3]);
      }
      if (x1 < 0) break;
      const f = Math.min(W * margen / (x1 - x0 + 1), H * margen / (y1 - y0 + 1));
      const bx = (x0 + x1) / 2, by = (y0 + y1) / 2;
      dx = dx * f - ((bx - W / 2) * f) / W;
      dy = dy * f - ((by - H / 2) * f) / H;
      zoom *= f;
      if (Math.abs(f - 1) < 0.01) break;
    }
    return { zoom, dx, dy };
  }

  // Imagen fija (para la versión impresa / PDF)
  function snapshot(name, W, H, o = {}) {
    const cv = document.createElement("canvas"); cv.width = W; cv.height = H;
    const ctx = cv.getContext("2d"); if (o.bg) { ctx.fillStyle = o.bg; ctx.fillRect(0, 0, W, H); }
    const a = o.fit === false ? { zoom: o.zoom ?? 1, dx: o.dx || 0, dy: o.dy || 0 } : fit(name, W, H, o);
    render(ctx, W, H, MODELS[name], { yaw: o.yaw ?? -0.62, pitch: o.pitch ?? -0.42, zoom: a.zoom }, o.t ?? 2.3,
           o.explode ?? 1, { ...o, dx: a.dx, dy: a.dy });
    return cv.toDataURL("image/png");
  }

  function legend(name) {
    LAYER = 0; HUD = false; AQUA = true;
    return MODELS[name].build(2.3, 1).filter(it => it.t === "L").map(it => ({ n: it.n, lines: it.lines, color: hc(it.c) }))
      .sort((a, b) => a.n - b.n);
  }

  window.Modelos3D = { Viewer, MODELS, snapshot, render, fit, legend };
})();
