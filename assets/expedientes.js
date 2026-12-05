/* Expedientes interactivos del cartel — carpetas laterales con fichas, fotos, videos y animaciones.
   Sin dependencias. Contenido: <script id="exp-datos" type="application/json"> (generado desde cartel/expedientes.py).
   Teclas: Esc cierra · ← → expediente anterior / siguiente. */
(function () {
  "use strict";
  const K = { tinta: "#042f2e", acento: "#0f766e", tenue: "#4f7a76", aqua: "#14b8a6", aqua2: "#2dd4bf", aqua3: "#5eead4",
              palido: "#ccfbf1", fondo: "#effcf9", oscuro: "#134e4a", linea: "rgba(4,47,46,.26)" };
  const FUENTE = '"PosterMono","Anonymous Pro","Liberation Mono",monospace';
  const datos = JSON.parse(document.getElementById("exp-datos").textContent);
  const porId = Object.fromEntries(datos.map(d => [d.id, d]));
  const orden = datos.map(d => d.id);
  const h = (tag, cls, html) => { const e = document.createElement(tag); if (cls) e.className = cls; if (html != null) e.innerHTML = html; return e; };
  const rnd = (a = 0, b = 1) => a + Math.random() * (b - a);
  const claro = c => { const n = parseInt(String(c).slice(1), 16); return (0.2126 * (n >> 16 & 255) + 0.7152 * (n >> 8 & 255) + 0.0722 * (n & 255)) / 255 > 0.6; };
  function semilla(s) { return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; }
  function gauss(r = Math.random) { let u = 0, v = 0; while (!u) u = r(); while (!v) v = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v); }

  /* ================================================================ raíz y carpeta */
  const raiz = h("div"); raiz.id = "exp-raiz"; raiz.setAttribute("aria-hidden", "true");
  raiz.innerHTML = '<div class="exp-velo"></div>';
  document.body.appendChild(raiz);
  const luz = h("div"); luz.id = "exp-luz";
  luz.innerHTML = '<div class="botones"><button data-a="color">COLOR ORIGINAL</button><button data-a="cerrar">✕ CERRAR</button></div><div class="marco"><img alt=""></div><p></p>';
  document.body.appendChild(luz);
  luz.addEventListener("click", e => {
    const a = e.target.dataset.a;
    if (a === "color") { luz.classList.toggle("color"); e.target.textContent = luz.classList.contains("color") ? "DUOTONO AQUA" : "COLOR ORIGINAL"; }
    else if (a === "cerrar" || e.target === luz) luz.classList.remove("abierto");
  });
  function ampliar(it) {
    luz.querySelector("img").src = it.src; luz.querySelector("img").alt = it.pie;
    luz.querySelector("p").innerHTML = it.pie + "<small>" + (it.enlace ? `<a href="${it.enlace}" target="_blank" rel="noopener">${it.credito} ↗</a>` : it.credito) + "</small>";
    luz.classList.remove("color"); luz.querySelector('[data-a="color"]').textContent = "COLOR ORIGINAL";
    luz.classList.add("abierto");
  }

  let actual = null, carpeta = null, paradas = [], origen = null;
  raiz.querySelector(".exp-velo").addEventListener("click", cerrar);

  function ladoDe(el) {
    const col = el && el.closest(".col");
    if (!col) return "der";
    const cols = [...document.querySelectorAll("main > .col")];
    return cols.indexOf(col) === cols.length - 1 ? "izq" : "der";   // tercera columna: la carpeta sale por la izquierda
  }
  function marcaActiva(id) {
    document.querySelectorAll(".exp-hot.exp-activo").forEach(e => e.classList.remove("exp-activo"));
    const el = origen && origen.dataset.exp === id ? origen : document.querySelector(`[data-exp="${id}"]`);
    if (el) el.classList.add("exp-activo");
    return el;
  }
  function detener() { paradas.forEach(f => { try { f(); } catch (e) { /* nada */ } }); paradas = []; }

  function abrir(id, el) {
    const d = porId[id]; if (!d) return;
    detener();
    origen = el || document.querySelector(`[data-exp="${id}"]`);
    const lado = ladoDe(origen), mismo = carpeta && carpeta.classList.contains(lado) && raiz.classList.contains("abierto");
    marcaActiva(id);
    if (carpeta && !mismo) carpeta.remove();
    if (!mismo) {
      carpeta = h("section", "exp-carpeta " + lado);
      carpeta.setAttribute("role", "dialog"); carpeta.setAttribute("aria-modal", "true");
      raiz.appendChild(carpeta);
    }
    carpeta.innerHTML = "";
    carpeta.setAttribute("aria-label", d.titulo);
    const i = orden.indexOf(id);
    const pest = h("div", "exp-pestana", `<i></i>EXPEDIENTE // ${d.codigo}`);
    const hoja = h("div", "exp-hoja");
    const tapa = mismo ? null : h("div", "exp-tapa", `<b>EXPEDIENTE</b><strong>${d.titulo}</strong><span>${d.codigo}</span>`);
    const cab = h("div", "exp-cab", `<div class="num">${d.codigo}</div><div class="tt"><h2>${d.titulo}</h2><p>${d.sub || ""}</p></div>`);
    const x = h("button", "exp-cerrar", "✕"); x.title = "Cerrar (Esc)"; x.onclick = cerrar; cab.appendChild(x);
    const cuerpo = h("div", "exp-cuerpo");
    const nav = h("div", "exp-nav");
    const ant = h("button", "", "◂ ANTERIOR"), sig = h("button", "", "SIGUIENTE ▸");
    ant.onclick = () => ir(-1); sig.onclick = () => ir(1);
    nav.append(ant, h("span", "cuenta", `${String(i + 1).padStart(2, "0")} / ${orden.length} · ESC CIERRA · ← →`), sig);
    hoja.append(cab, cuerpo, nav);
    carpeta.append(pest, hoja); if (tapa) carpeta.appendChild(tapa);
    d.bloques.forEach((b, k) => { const e = bloque(b); if (e) { e.style.animationDelay = (mismo ? 0.05 : 0.75) + k * 0.09 + "s"; cuerpo.appendChild(e); } });
    actual = id;
    raiz.setAttribute("aria-hidden", "false");
    requestAnimationFrame(() => raiz.classList.add("abierto"));
    x.focus({ preventScroll: true });
  }
  function cerrar() {
    detener(); raiz.classList.remove("abierto"); raiz.setAttribute("aria-hidden", "true"); actual = null;
    document.querySelectorAll(".exp-hot.exp-activo").forEach(e => e.classList.remove("exp-activo"));
    const c = carpeta; setTimeout(() => { if (!actual && c) c.remove(); }, 600); carpeta = null;
  }
  function ir(paso) {
    if (!actual) return;
    const id = orden[(orden.indexOf(actual) + paso + orden.length) % orden.length];
    const el = document.querySelector(`[data-exp="${id}"]`);
    if (el) window.Cartel ? window.Cartel.mostrar(el) : el.scrollIntoView({ block: "center", inline: "center", behavior: "smooth" });
    abrir(id, el);
  }
  addEventListener("keydown", e => {
    if (luz.classList.contains("abierto")) { if (e.key === "Escape") luz.classList.remove("abierto"); return; }
    if (!actual) return;
    if (e.target.matches && e.target.matches("input, textarea")) return;
    if (e.key === "Escape") cerrar();
    else if (e.key === "ArrowRight") { e.preventDefault(); ir(1); }
    else if (e.key === "ArrowLeft") { e.preventDefault(); ir(-1); }
  });

  /* ================================================================ bloques */
  function bloque(b) {
    const e = h("div", "exp-b " + b.tipo);
    const et = t => { if (t) e.appendChild(h("div", "et", t)); };
    if (b.tipo === "texto") { et(b.titulo); e.appendChild(h("p", "", b.html)); }
    else if (b.tipo === "aviso") { e.appendChild(h("p", "", b.html)); }
    else if (b.tipo === "ficha") {
      et(b.titulo);
      const dl = h("dl", "exp-ficha"); b.filas.forEach(([k, v]) => { dl.appendChild(h("dt", "", k)); dl.appendChild(h("dd", "", v)); });
      e.appendChild(dl);
    } else if (b.tipo === "fotos") {
      et(b.titulo || (b.items.length > 1 ? "Imágenes" : "Imagen"));
      const g = h("div", "exp-fotos" + (b.items.length === 1 ? " una" : ""));
      b.items.forEach((it, k) => {
        const f = h("figure");
        f.innerHTML = `<div class="exp-duo"><img loading="lazy" src="${it.src}" alt=""></div>` + (b.items.length > 1 ? `<b>${String.fromCharCode(65 + k)}</b>` : "") +
                      `<figcaption>${it.pie}<small>${it.credito}</small></figcaption>`;
        f.querySelector("img").alt = it.pie;
        f.onclick = () => ampliar(it);
        g.appendChild(f);
      });
      e.appendChild(g);
    } else if (b.tipo === "video") {
      et("Video real");
      const v = h("div", "exp-video");
      v.innerHTML = `<div class="duo"></div><img loading="lazy" alt="" src="https://i.ytimg.com/vi/${b.yt}/hqdefault.jpg" style="position:absolute;inset:0">` +
                    `<div class="hud"><span>▸ VIDEO // ${b.canal.toUpperCase()}</span><i>${b.dur}</i></div><div class="play" aria-hidden="true"></div>`;
      v.setAttribute("role", "button"); v.tabIndex = 0; v.setAttribute("aria-label", "Reproducir: " + b.titulo);
      const enYT = "https://www.youtube.com/watch?v=" + b.yt;
      // abierto como archivo (file://), YouTube rechaza el reproductor incrustado (error 153: sin página de origen);
      // en ese caso el video se abre en YouTube
      const local = location.protocol === "file:";
      if (local) v.querySelector(".hud span").textContent = "▸ VIDEO // " + b.canal.toUpperCase() + " // SE ABRE EN YOUTUBE";
      const play = () => {
        if (local) { window.open(enYT, "_blank", "noopener"); return; }
        if (v.classList.contains("activo")) return;
        v.classList.add("activo");
        v.innerHTML = `<iframe src="https://www.youtube-nocookie.com/embed/${b.yt}?autoplay=1&rel=0&modestbranding=1&playsinline=1" title="${b.titulo.replace(/"/g, "&quot;")}" ` +
                      `allow="autoplay; encrypted-media; picture-in-picture; fullscreen" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>`;
      };
      v.onclick = play; v.onkeydown = ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); play(); } };
      e.appendChild(v);
      e.appendChild(h("div", "exp-vpie", `<b>${b.titulo}</b><small>${b.canal} · ${b.dur} · <a href="${enYT}" target="_blank" rel="noopener">Ver en YouTube ↗</a>${b.nota ? " · " + b.nota : ""}</small>` +
        (navigator.onLine === false ? '<br><span class="sin-red">Sin conexión: el video necesita internet.</span>' : "")));
    } else if (b.tipo === "anim") {
      et(b.titulo + (b.ilustracion ? '<span class="pill ilu">ILUSTRACIÓN</span>' : ""));
      const f = ANIM[b.nombre];
      if (f) { const stop = f(e, b); if (stop) paradas.push(stop); }
      if (b.pie) e.appendChild(h("p", "exp-apie", b.pie));
    } else if (b.tipo === "modelo3d") {
      et(b.titulo);
      const caja = h("div", "exp-lienzo alto");
      const cv = h("canvas", "arrastre"); caja.appendChild(cv);
      const amp = h("button", "exp-ampliar", "⛶ PANTALLA COMPLETA");
      caja.appendChild(amp);
      const ley = h("ol", "exp-leyenda");
      const marco = h("div", "exp-visor3d"); marco.append(caja, ley); e.appendChild(marco);
      const ctl = h("div", "exp-ctl");
      const nombres = { propuesta: "Propuesta", dishbrain: "DishBrain", brainoware: "Brainoware", neuroplatform: "Neuroplatform" };
      const bs = Object.entries(nombres).map(([k, n]) => { const x = h("button", k === b.modelo ? "activo" : "", n); x.dataset.m = k; return x; });
      bs.forEach(x => ctl.appendChild(x));
      const modos = [["numeros", "ETIQUETAS: NÚMEROS"], [undefined, "ETIQUETAS: COMPLETAS"], [false, "ETIQUETAS: OCULTAS"]];
      const be = h("button", "", modos[0][1]); be.title = "Cambiar cómo se muestran las etiquetas"; ctl.appendChild(be);
      const lab = h("label", "", 'Separar capas <input type="range" min="0" max="100" value="100">');
      ctl.appendChild(lab); e.appendChild(ctl);
      if (b.pie) e.appendChild(h("p", "exp-apie", b.pie));
      requestAnimationFrame(() => {
        if (!window.Modelos3D) return;
        const v = new Modelos3D.Viewer(cv, b.modelo, { mono: true, aqua: true, labels: "numeros" });
        let modo = 0;
        const leyenda = k => {
          ley.innerHTML = "";
          (Modelos3D.legend ? Modelos3D.legend(k) : []).forEach(it => {
            const li = h("li", "", `<i style="--c:${it.color};color:${claro(it.color) ? "#042f2e" : "#fff"}">${it.n}</i><span><b>${it.lines[0]}</b> ${it.lines.slice(1).join(" ")}</span>`);
            li.onmouseenter = () => { v.highlight = it.n; li.classList.add("activo"); };
            li.onmouseleave = () => { v.highlight = null; li.classList.remove("activo"); };
            li.onclick = () => { v.highlight = v.highlight === it.n ? null : it.n; };
            ley.appendChild(li);
          });
          ley.style.display = modos[modo][0] === "numeros" ? "" : "none";
        };
        const rg = lab.querySelector("input");
        const muestra = k => { lab.style.visibility = k === "propuesta" ? "visible" : "hidden"; leyenda(k); };
        muestra(b.modelo);
        bs.forEach(x => x.onclick = () => { v.set(x.dataset.m); bs.forEach(y => y.classList.toggle("activo", y === x)); muestra(x.dataset.m); });
        be.onclick = () => { modo = (modo + 1) % modos.length; v.o.labels = modos[modo][0]; be.textContent = modos[modo][1]; v.ajustar(); leyenda(v.name); };
        rg.oninput = () => { v.manualExplode = rg.value / 100; };
        amp.onclick = () => document.fullscreenElement ? document.exitFullscreen() : marco.requestFullscreen();
        paradas.push(() => { v.loop = () => {}; });
      });
    }
    return e;
  }

  /* ================================================================ utilidades de lienzo */
  function lienzo(padre, { alto = 340, arrastre = false } = {}) {
    const caja = h("div", "exp-lienzo"); caja.style.height = alto + "px";
    const cv = h("canvas", arrastre ? "arrastre" : ""); caja.appendChild(cv); padre.appendChild(caja);
    const L = { caja, cv, ctx: cv.getContext("2d"), W: 0, H: 0, dpr: 1, vivo: true };
    const ajusta = () => { const r = cv.getBoundingClientRect(); L.dpr = Math.min(devicePixelRatio || 1, 2); L.W = r.width; L.H = r.height;
                           cv.width = Math.max(10, r.width * L.dpr); cv.height = Math.max(10, r.height * L.dpr); };
    const ro = new ResizeObserver(ajusta); ro.observe(cv); ajusta();
    L.bucle = fn => { let t0 = performance.now(), ult = t0;
      const paso = n => { if (!L.vivo) return; const dt = Math.min(0.05, (n - ult) / 1000); ult = n;
        requestAnimationFrame(paso); if (L.W < 60 || L.H < 60) return;   // aún sin tamaño: no dibujar
        const c = L.ctx; c.setTransform(L.dpr, 0, 0, L.dpr, 0, 0); c.clearRect(0, 0, L.W, L.H);
        try { fn(c, (n - t0) / 1000, dt); } catch (err) { console.warn(err); } };
      requestAnimationFrame(paso); };
    L.parar = () => { L.vivo = false; ro.disconnect(); };
    return L;
  }
  function controles(padre) { const c = h("div", "exp-ctl"); padre.appendChild(c); return c; }
  function boton(c, txt, fn, activo) { const b = h("button", activo ? "activo" : "", txt); b.onclick = fn; c.appendChild(b); return b; }
  function txt(c, s, x, y, { tam = 12, peso = 400, color = K.tinta, al = "left", base = "alphabetic", fondo = false } = {}) {
    c.font = `${peso} ${tam}px ${FUENTE}`; c.textAlign = al; c.textBaseline = base;
    if (fondo) {                       // recuadro blanco detrás: el texto nunca queda encima de una línea
      const w = c.measureText(s).width, x0 = al === "center" ? x - w / 2 : al === "right" ? x - w : x;
      c.fillStyle = "rgba(255,255,255,.92)"; c.fillRect(x0 - 3, y - tam * 0.95, w + 6, tam * 1.3);
    }
    c.fillStyle = color; c.fillText(s, x, y);
  }
  function caja(c, x, y, w, hh, borde = K.tinta, relleno = "#fff", g = 1.5) { c.fillStyle = relleno; c.fillRect(x, y, w, hh); c.strokeStyle = borde; c.lineWidth = g; c.strokeRect(x + .5, y + .5, w, hh); }
  function ejes(c, x0, y0, x1, y1, ex, ey) {
    c.strokeStyle = K.tinta; c.lineWidth = 1.5; c.beginPath(); c.moveTo(x0, y0); c.lineTo(x0, y1); c.lineTo(x1, y1); c.stroke();
    if (ex) txt(c, ex, (x0 + x1) / 2, y1 + 26, { tam: 11, color: K.tenue, al: "center" });
    if (ey) { c.save(); c.translate(x0 - 30, (y0 + y1) / 2); c.rotate(-Math.PI / 2); txt(c, ey, 0, 0, { tam: 11, color: K.tenue, al: "center" }); c.restore(); }
  }

  /* ================================================================ animaciones */
  const ANIM = {};

  /* ---------- deriva y recuperación (exactitud vs. ventanas) ---------- */
  ANIM.deriva = function (padre) {
    const L = lienzo(padre, { alto: 330 });
    const N = 220, DER = 70, base = 0.86, umbral = 0.9 * base, r = semilla(7);
    const ruido = Array.from({ length: 5 }, () => Array.from({ length: N }, () => gauss(r) * 0.018));
    const suav = a => a.map((_, i) => { let s = 0, n = 0; for (let k = Math.max(0, i - 4); k <= i; k++) { s += a[k]; n++; } return s / n; });
    const cur = {
      A: i => i < DER ? base : 0.55 + (base - 0.03 - 0.55) / (1 + Math.exp(-(i - DER - 75) / 14)),
      B: i => i < DER ? base : 0.56 + 0.04 * (1 - Math.exp(-(i - DER) / 60)),
      D: i => i < DER ? base : 0.54,
      E: i => i < DER ? base : 0.55 + (base - 0.02 - 0.55) * (1 - Math.exp(-(i - DER) / 9)),
    };
    const est = { A: [K.tinta, 3, []], B: [K.acento, 2, [7, 5]], D: [K.tenue, 2, [2, 4]], E: [K.aqua, 2.5, []] };
    const nom = { A: "A · cerrado (hipótesis)", B: "B · sin retroalimentar", D: "D · red congelada", E: "E · red reentrenada" };
    const ser = {}; Object.keys(cur).forEach((k, j) => { ser[k] = suav(Array.from({ length: N }, (_, i) => Math.min(0.97, cur[k](i) + ruido[j][i]))); });
    let rec = null; for (let i = DER; i < N - 10; i++) if (ser.A.slice(i, i + 10).every(v => v >= umbral)) { rec = i; break; }
    let t0 = -1, vis = { A: 1, B: 1, D: 1, E: 1 };
    const ctl = controles(padre);
    boton(ctl, "▸ APLICAR DERIVA", () => { t0 = performance.now(); });
    Object.keys(nom).forEach(k => { const b = boton(ctl, k, () => { vis[k] = !vis[k]; b.classList.toggle("activo", !!vis[k]); }, true); b.title = nom[k]; });
    L.bucle((c, t) => {
      const W = L.W, H = L.H, x0 = 56, y0 = 22, x1 = W - 175, y1 = H - 40;
      const X = i => x0 + (x1 - x0) * i / (N - 1), Y = v => y1 - (y1 - y0) * (v - 0.4) / 0.6;
      ejes(c, x0, y0, x1, y1, "ventanas de 1 s →", "exactitud");
      [0.5, 0.6, 0.7, 0.8, 0.9, 1].forEach(v => { txt(c, v.toFixed(1), x0 - 6, Y(v) + 4, { tam: 10, color: K.tenue, al: "right" }); c.strokeStyle = "rgba(4,47,46,.08)"; c.beginPath(); c.moveTo(x0, Y(v)); c.lineTo(x1, Y(v)); c.stroke(); });
      const prog = t0 < 0 ? DER : Math.min(N, DER + (performance.now() - t0) / 1000 * 38);
      if (t0 > 0 && prog >= N && performance.now() - t0 > 9000) t0 = -1;
      // umbral
      c.setLineDash([6, 5]); c.strokeStyle = K.oscuro; c.lineWidth = 1.5; c.beginPath(); c.moveTo(x0, Y(umbral)); c.lineTo(x1, Y(umbral)); c.stroke(); c.setLineDash([]);
      txt(c, "umbral: 90 % de la mediana previa", x0 + 6, Y(umbral) + 14, { tam: 10, peso: 700, color: K.oscuro, fondo: true });
      // deriva
      if (prog > DER) { c.fillStyle = "rgba(20,184,166,.08)"; c.fillRect(X(DER), y0, X(Math.min(prog, N - 1)) - X(DER), y1 - y0);
        c.strokeStyle = K.tinta; c.lineWidth = 2; c.beginPath(); c.moveTo(X(DER), y0); c.lineTo(X(DER), y1); c.stroke();
        txt(c, "DERIVA", X(DER) + 5, y0 + 12, { tam: 11, peso: 700, fondo: true }); }
      Object.keys(ser).forEach(k => {
        if (!vis[k]) return; const [col, gr, da] = est[k];
        c.strokeStyle = col; c.lineWidth = gr; c.setLineDash(da); c.beginPath();
        for (let i = 0; i < Math.floor(prog); i++) { const p = [X(i), Y(ser[k][i])]; i ? c.lineTo(...p) : c.moveTo(...p); }
        c.stroke(); c.setLineDash([]);
      });
      if (vis.A && rec && prog > rec + 10) {
        c.fillStyle = K.tinta; c.beginPath(); c.arc(X(rec), Y(ser.A[rec]), 5, 0, 7); c.fill();
        c.strokeStyle = K.tinta; c.lineWidth = 1; c.beginPath(); c.moveTo(X(rec), Y(ser.A[rec]) + 6); c.lineTo(X(rec), y1 - 30); c.stroke();
        txt(c, `A se recupera: ${rec - DER} ventanas`, Math.min(X(rec), x1 - 4), y1 - 16, { tam: 11, peso: 700, al: X(rec) > x1 - 190 ? "right" : "left", fondo: true });
      }
      // leyenda
      let ly = y0 + 6; Object.keys(nom).forEach(k => { const [col, gr, da] = est[k]; c.globalAlpha = vis[k] ? 1 : .3; c.strokeStyle = col; c.lineWidth = gr; c.setLineDash(da);
        c.beginPath(); c.moveTo(x1 + 8, ly + 26); c.lineTo(x1 + 30, ly + 26); c.stroke(); c.setLineDash([]);
        nom[k].split(" · ").forEach((s, j) => txt(c, s, x1 + 34, ly + 30 + j * 12, { tam: 10, peso: j ? 400 : 700, color: K.tinta })); ly += 36; c.globalAlpha = 1; });
    });
    return L.parar;
  };

  /* ---------- raster de espigas ---------- */
  ANIM.raster = function (padre) {
    const L = lienzo(padre, { alto: 300 }), F = 16, esp = Array.from({ length: F }, () => []), pob = [];
    let rafaga = 0, prox = 1.5, tt = 0;
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, x0 = 70, x1 = W - 12, yR = 14, hR = H - 100, VENT = 5;
      tt = t; if (t > prox) { rafaga = 0.18; prox = t + rnd(1.6, 3.2); }
      rafaga = Math.max(0, rafaga - dt);
      let n = 0;
      for (let f = 0; f < F; f++) { const tasa = 2.5 + (f % 5) + (rafaga > 0 ? 70 : 0); if (Math.random() < tasa * dt) { esp[f].push(t); n++; } esp[f] = esp[f].filter(s => s > t - VENT); }
      pob.push([t, n]); while (pob.length && pob[0][0] < t - VENT) pob.shift();
      const X = s => x1 - (t - s) / VENT * (x1 - x0);
      for (let f = 0; f < F; f++) {
        const y = yR + f * hR / F; txt(c, "E" + String(f + 1).padStart(2, "0"), x0 - 10, y + hR / F * .7, { tam: 10, color: K.tenue, al: "right" });
        c.strokeStyle = "rgba(4,47,46,.07)"; c.beginPath(); c.moveTo(x0, y + hR / F / 2); c.lineTo(x1, y + hR / F / 2); c.stroke();
        c.strokeStyle = K.tinta; c.lineWidth = 1.6; c.beginPath();
        esp[f].forEach(s => { const x = X(s); c.moveTo(x, y + 2); c.lineTo(x, y + hR / F - 2); }); c.stroke();
      }
      // tasa poblacional
      const yb = H - 34, hb = 48, bins = 100, cuenta = new Array(bins).fill(0);
      pob.forEach(([s, k]) => { const b = Math.floor((s - (t - VENT)) / VENT * bins); if (b >= 0 && b < bins) cuenta[b] += k; });
      c.fillStyle = K.aqua; cuenta.forEach((k, b) => { const hh = Math.min(hb, k * 3); c.fillRect(x0 + b * (x1 - x0) / bins, yb - hh, (x1 - x0) / bins - 1, hh); });
      c.strokeStyle = K.tinta; c.beginPath(); c.moveTo(x0, yb); c.lineTo(x1, yb); c.stroke();
      txt(c, "tasa de red", x0 - 10, yb - 6, { tam: 10, color: K.tenue, al: "right" });
      txt(c, "← 5 s", x0, H - 12, { tam: 10, color: K.tenue }); txt(c, "ahora", x1, H - 12, { tam: 10, color: K.tenue, al: "right" });
      if (rafaga > 0) txt(c, "RÁFAGA DE RED", x1 - 4, yR + 12, { tam: 11, peso: 700, color: K.acento, al: "right", fondo: true });
    });
    return L.parar;
  };

  /* ---------- organoide 3D (nube de neuronas con actividad) ---------- */
  function organoide(padre, { mea = false, alto = 420 } = {}) {
    const L = lienzo(padre, { alto, arrastre: true }), r = semilla(mea ? 11 : 5);
    const N = mea ? 620 : 900, R = 1;
    const lobulos = Array.from({ length: 7 }, () => { const v = [gauss(r), gauss(r), gauss(r)], n = Math.hypot(...v); return { c: v.map(a => a / n), a: 0.06 + r() * 0.12 }; });
    const radio = d => R * (1 + lobulos.reduce((s, l) => s + l.a * Math.pow(Math.max(0, d[0] * l.c[0] + d[1] * l.c[1] + d[2] * l.c[2]), 3), 0));
    const P = [];
    for (let i = 0; i < N; i++) {
      const v = [gauss(r), gauss(r), gauss(r)], n = Math.hypot(...v), d = v.map(a => a / n);
      const capa = i < N * 0.62 ? 0.86 + r() * 0.14 : Math.cbrt(r()) * 0.85;   // corteza densa + interior
      const rr = radio(d) * capa;
      P.push({ p: d.map(a => a * rr), sup: capa > 0.85, v: 0, ref: 0, vec: [] });
    }
    // rosetas (zonas tipo ventrículo) en el interior
    const ros = Array.from({ length: 4 }, () => { const v = [gauss(r), gauss(r), gauss(r)], n = Math.hypot(...v); return v.map(a => a / n * 0.5); });
    for (let i = 0; i < N; i++) { const a = P[i].p, dist = [];
      for (let j = 0; j < N; j++) if (j !== i) { const b = P[j].p, dd = (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2; if (dd < 0.05) dist.push([dd, j]); }
      dist.sort((x, y) => x[0] - y[0]); P[i].vec = dist.slice(0, 4).map(x => x[1]); }
    const ELEC = mea ? (() => { const e = []; for (let i = -5; i <= 5; i++) for (let j = -5; j <= 5; j++) e.push({ x: i * 0.22, z: j * 0.22, v: 0 }); return e; })() : [];
    const cam = { yaw: 0.6, pitch: mea ? 0.5 : 0.25, zoom: 1 }, inicio = { ...cam };
    let auto = true, ocio = 0, modo = "superficie", prox = 1.2, finRafaga = 0;
    const cv = L.cv; const pts = new Map(); let pd = null;
    cv.addEventListener("pointerdown", e => { cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]); auto = false; ocio = 0; });
    cv.addEventListener("pointermove", e => { if (!pts.has(e.pointerId)) return; const pr = pts.get(e.pointerId); pts.set(e.pointerId, [e.clientX, e.clientY]);
      if (pts.size === 2) { const [a, b] = [...pts.values()], d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (pd) cam.zoom = Math.max(0.5, Math.min(3.5, cam.zoom * d / pd)); pd = d; return; }
      cam.yaw += (e.clientX - pr[0]) * 0.01; cam.pitch = Math.max(-1.2, Math.min(1.3, cam.pitch + (e.clientY - pr[1]) * 0.008)); ocio = 0; });
    const up = e => { pts.delete(e.pointerId); pd = null; }; cv.addEventListener("pointerup", up); cv.addEventListener("pointercancel", up);
    cv.addEventListener("wheel", e => { e.preventDefault(); cam.zoom = Math.max(0.5, Math.min(3.5, cam.zoom * (e.deltaY < 0 ? 1.1 : 0.91))); ocio = 0; }, { passive: false });
    cv.addEventListener("dblclick", () => { Object.assign(cam, inicio); auto = true; });
    const ctl = controles(padre);
    const modos = mea ? [] : [["superficie", "SUPERFICIE"], ["corte", "CORTE"], ["actividad", "SOLO ACTIVIDAD"]];
    const bs = modos.map(([k, t]) => boton(ctl, t, () => { modo = k; bs.forEach(b => b.classList.toggle("activo", b.dataset.k === k)); }, k === modo));
    bs.forEach((b, i) => b.dataset.k = modos[i][0]);
    boton(ctl, "▸ PROVOCAR RÁFAGA", () => { prox = 0; });
    const amp = h("button", "exp-ampliar", "⛶ PANTALLA COMPLETA"); amp.onclick = () => document.fullscreenElement ? document.exitFullscreen() : L.caja.requestFullscreen(); L.caja.appendChild(amp);
    L.bucle((c, t, dt) => {
      ocio += dt; if (!auto && ocio > 6) auto = true; if (auto) cam.yaw += dt * 0.25;
      // dinámica: disparo espontáneo + propagación + ráfagas
      let rafaga = false; if (t > prox) { rafaga = true; prox = t + rnd(3, 5.5); }
      const sem = rafaga ? Math.floor(rnd(0, N)) : -1;
      P.forEach((q, i) => { q.v *= Math.exp(-dt * 6); q.ref = Math.max(0, q.ref - dt);
        if (q.ref === 0 && (Math.random() < dt * 0.05 || i === sem)) { q.v = 1; q.ref = 0.25; q.dispara = true; q.rafaga = i === sem; } });
      if (rafaga) finRafaga = t + 0.6;
      P.forEach(q => { if (q.dispara) { q.dispara = false; q.vec.forEach(j => { const w = P[j]; if (w.ref === 0 && Math.random() < (q.rafaga ? 0.5 : 0.07)) { w.prox = (w.prox || 0) + 1; w.contagio = t < finRafaga; } }); } });
      P.forEach(q => { if (q.prox) { q.prox = 0; if (q.ref === 0) { q.v = 1; q.ref = 0.3; q.dispara = true; q.rafaga = q.contagio; } } });
      // proyección
      const W = L.W, H = L.H, s = Math.min(W, H) * (mea ? 0.27 : 0.33) * cam.zoom, cx = W / 2, cy = H / 2 + (mea ? -H * 0.04 : 0), D = mea ? 6 : 3.2;
      const cyw = Math.cos(cam.yaw), syw = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
      const pr = ([x, y, z]) => { const x1 = x * cyw - z * syw, z1 = x * syw + z * cyw, y1 = y * cp - z1 * sp, z2 = y * sp + z1 * cp, f = D / (D + z2); return [cx + x1 * s * f, cy - y1 * s * f, z2, f]; };
      // electrodos (MEA) bajo el organoide
      if (mea) {
        const y0 = -1.06;
        c.fillStyle = "rgba(4,47,46,.07)"; c.beginPath(); [[-1.4, -1.4], [1.4, -1.4], [1.4, 1.4], [-1.4, 1.4]].forEach(([x, z], k) => { const p = pr([x, y0 - .02, z]); k ? c.lineTo(p[0], p[1]) : c.moveTo(p[0], p[1]); }); c.closePath(); c.fill();
        c.strokeStyle = K.tinta; c.lineWidth = 1.2; c.stroke();
        ELEC.forEach(e => { e.v *= Math.exp(-dt * 4);
          P.forEach(q => { if (q.v > .95 && q.p[1] < -0.35) { const d = (q.p[0] - e.x) ** 2 + (q.p[2] - e.z) ** 2; if (d < 0.04) e.v = 1; } });
          const p = pr([e.x, y0, e.z]), sz = 5 * p[3] * cam.zoom;
          c.fillStyle = e.v > 0.05 ? `rgba(20,184,166,${0.35 + 0.65 * e.v})` : "#99f6e4"; c.fillRect(p[0] - sz / 2, p[1] - sz / 2, sz, sz);
          c.strokeStyle = K.oscuro; c.lineWidth = .8; c.strokeRect(p[0] - sz / 2, p[1] - sz / 2, sz, sz);
          if (e.v > 0.5) { c.strokeStyle = `rgba(15,118,110,${e.v * .6})`; c.beginPath(); c.arc(p[0], p[1], sz * (2.6 - e.v), 0, 7); c.stroke(); }
        });
        const a = pr([1.4, y0, 1.4]); txt(c, "HD-MEA · electrodos", a[0] + 6, a[1] + 16, { tam: 11, peso: 700, color: K.oscuro, fondo: true });
      }
      if (modo !== "actividad") { const g = c.createRadialGradient(cx - s * .25, cy - s * .3, s * .1, cx, cy, s * 1.15);
        g.addColorStop(0, "rgba(204,251,241,.85)"); g.addColorStop(.75, "rgba(94,234,212,.35)"); g.addColorStop(1, "rgba(20,184,166,0)");
        c.fillStyle = g; c.beginPath(); c.arc(cx, cy, s * 1.15, 0, 7); c.fill(); }
      const L2 = P.map((q, i) => { const p = pr(q.p); return { i, x: p[0], y: p[1], z: p[2], f: p[3], q }; })
                  .filter(o => modo !== "corte" || o.q.p[0] * cyw - o.q.p[2] * syw < 0.15)
                  .sort((a, b) => b.z - a.z);
      // neuritas
      c.lineWidth = 0.7;
      L2.forEach(o => { if (modo === "actividad" && o.q.v < .2) return; o.q.vec.slice(0, 2).forEach(j => { const b = pr(P[j].p); const a = 0.05 + 0.45 * Math.max(o.q.v, P[j].v);
        c.strokeStyle = `rgba(15,118,110,${a})`; c.beginPath(); c.moveTo(o.x, o.y); c.lineTo(b[0], b[1]); c.stroke(); }); });
      // rosetas en corte
      if (modo === "corte") ros.forEach(rp => { const p = pr(rp); c.strokeStyle = K.oscuro; c.lineWidth = 2; c.beginPath(); c.arc(p[0], p[1], 0.11 * s * p[3], 0, 7); c.stroke();
        c.fillStyle = "rgba(204,251,241,.8)"; c.fill(); });
      L2.forEach(o => {
        const prof = (1.3 - o.z) / 2.6, act = o.q.v;
        if (modo === "actividad" && act < .05) { c.fillStyle = "rgba(4,47,46,.08)"; c.fillRect(o.x - 1, o.y - 1, 2, 2); return; }
        const rad = (o.q.sup ? 2.6 : 2.1) * o.f * cam.zoom * (1 + act * 1.6);
        if (act > .25) { c.fillStyle = `rgba(94,234,212,${act * .35})`; c.beginPath(); c.arc(o.x, o.y, rad * 2.3, 0, 7); c.fill(); }
        const tono = act > .25 ? K.aqua : (prof > .55 ? K.oscuro : prof > .35 ? K.acento : "#5c9a94");
        c.fillStyle = act > .6 ? "#ffffff" : tono; c.beginPath(); c.arc(o.x, o.y, rad, 0, 7); c.fill();
        if (act > .6) { c.strokeStyle = K.acento; c.lineWidth = 1.2; c.stroke(); }
      });
      // escala y rótulos HUD
      const esc = s; c.strokeStyle = K.tinta; c.lineWidth = 2; c.beginPath(); c.moveTo(14, H - 16); c.lineTo(14 + esc, H - 16); c.stroke();
      txt(c, "≈ 250 µm", 14, H - 22, { tam: 10.5, peso: 700 });
      txt(c, mea ? "ORGANOIDE SOBRE HD-MEA" : "ORGANOIDE CEREBRAL · Ø ≈ 500 µm", 12, 18, { tam: 11.5, peso: 700, color: K.acento });
      const act = P.filter(q => q.v > .6).length; txt(c, `neuronas activas: ${String(act).padStart(3, " ")}`, 12, 34, { tam: 10.5, color: K.tenue });
      if (act > N * 0.12) txt(c, "RÁFAGA DE RED", W - 12, 18, { tam: 11.5, peso: 700, color: K.tinta, al: "right" });
    });
    return L.parar;
  }
  ANIM.organoide3d = p => organoide(p, {});
  ANIM["organoide-mea"] = p => organoide(p, { mea: true, alto: 400 });

  /* ---------- bucle: el diagrama del cartel ampliado y recorrido ---------- */
  ANIM.bucle = function (padre) {
    const g = h("div", "exp-bucle"); padre.appendChild(g);
    const orig = document.querySelector("svg.bucle");
    const svg = orig ? orig.cloneNode(true) : h("div", "", "");
    g.appendChild(svg);
    const pasos = [
      ["1 Datos con deriva", "Series sintéticas de 8 canales; en un momento fijado, su distribución cambia.", [20, 4, 90, 22]],
      ["2 Codificación", "Cada valor → tasa de pulsos de 4 a 40 Hz en un electrodo de entrada.", [9, 44, 112, 36]],
      ["3 Estimulación", "El HD-MEA entrega los pulsos al organoide (75 mV).", [179, 44, 112, 36]],
      ["4 Red neuronal viva", "El organoide responde; su dinámica puede cambiar con la retroalimentación.", [179, 134, 112, 36]],
      ["5 Registro y decodificación", "Espigas por electrodo → tasas → regresión logística congelada → clase.", [9, 134, 112, 36]],
      ["6 ¿Acierto?", "La clase se compara con la etiqueta verdadera.", [92, 80, 116, 54]],
      ["Retroalimentación", "Acierto: estímulo predecible. Error: estímulo aleatorio.", [182, 76, 50, 30]],
      ["Supervisión humana", "Fuera del bucle: valida, descarta cultivos o redefine el protocolo, sin tocar la lectura.", [140, 182, 156, 64]],
    ];
    const ol = h("ol", "exp-pasos"); g.appendChild(ol);
    const lis = pasos.map(([t, d], i) => { const li = h("li", "", `<b>${t}</b><span>${d}</span>`); li.onclick = () => { fijo = true; ir(i); }; ol.appendChild(li); return li; });
    let foco = null;
    if (svg.tagName && svg.tagName.toLowerCase() === "svg") {
      foco = document.createElementNS("http://www.w3.org/2000/svg", "rect");
      foco.setAttribute("fill", "rgba(94,234,212,.28)"); foco.setAttribute("stroke", K.tinta); foco.setAttribute("stroke-width", "2.2");
      foco.setAttribute("stroke-dasharray", "5 3"); svg.insertBefore(foco, svg.children[1] || null);
    }
    let i = 0, fijo = false;
    const ir = k => { i = k; lis.forEach((l, j) => l.classList.toggle("activo", j === k)); if (foco) { const [x, y, w, hh] = pasos[k][2]; foco.setAttribute("x", x - 4); foco.setAttribute("y", y - 4); foco.setAttribute("width", w + 8); foco.setAttribute("height", hh + 8); } };
    ir(0);
    const id = setInterval(() => { if (!fijo) ir((i + 1) % pasos.length); }, 2600);
    return () => clearInterval(id);
  };

  /* ---------- mapa de actividad del HD-MEA ---------- */
  ANIM.mea = function (padre) {
    const L = lienzo(padre, { alto: 330 }), C = 34, F = 18, v = new Float32Array(C * F);
    const fuentes = Array.from({ length: 5 }, () => ({ x: rnd(4, C - 4), y: rnd(3, F - 3), vx: rnd(-1, 1), vy: rnd(-1, 1), t: 0 }));
    const ent = [], sal = []; for (let k = 0; k < 8; k++) { ent.push([4 + (k % 4) * 2, 5 + Math.floor(k / 4) * 3]); sal.push([C - 11 + (k % 4) * 2, 9 + Math.floor(k / 4) * 3]); }
    const ondas = []; let prox = 0.5;
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, m = 16, paso = Math.min((W - 2 * m - 150) / C, (H - 2 * m - 28) / F), x0 = m, y0 = m + 24;
      for (let k = 0; k < v.length; k++) v[k] *= Math.exp(-dt * 3);
      fuentes.forEach(f => { f.x += f.vx * dt * 2; f.y += f.vy * dt * 2; if (f.x < 2 || f.x > C - 2) f.vx *= -1; if (f.y < 2 || f.y > F - 2) f.vy *= -1;
        if (Math.random() < dt * 4) for (let i = 0; i < C; i++) for (let j = 0; j < F; j++) { const d = (i - f.x) ** 2 + (j - f.y) ** 2; if (d < 6) v[j * C + i] = Math.max(v[j * C + i], Math.exp(-d / 2.5)); } });
      if (t > prox) { prox = t + 1.6; ent.forEach(([i, j]) => ondas.push({ i, j, t })); }
      for (let i = 0; i < C; i++) for (let j = 0; j < F; j++) {
        const a = v[j * C + i], x = x0 + i * paso, y = y0 + j * paso;
        c.fillStyle = a > .04 ? `rgba(20,184,166,${0.2 + a * 0.8})` : "#e6faf6"; c.fillRect(x + 1, y + 1, paso - 2, paso - 2);
      }
      ent.forEach(([i, j]) => { c.strokeStyle = K.aqua; c.lineWidth = 2.2; c.strokeRect(x0 + i * paso, y0 + j * paso, paso, paso); });
      sal.forEach(([i, j]) => { c.strokeStyle = K.tinta; c.lineWidth = 2.2; c.strokeRect(x0 + i * paso, y0 + j * paso, paso, paso); });
      for (let k = ondas.length - 1; k >= 0; k--) { const o = ondas[k], e = t - o.t; if (e > 0.8) { ondas.splice(k, 1); continue; }
        c.strokeStyle = `rgba(20,184,166,${1 - e / .8})`; c.lineWidth = 1.5; c.beginPath(); c.arc(x0 + (o.i + .5) * paso, y0 + (o.j + .5) * paso, paso * (0.6 + e * 4), 0, 7); c.stroke(); }
      txt(c, "VISTA SUPERIOR DEL CHIP · cada cuadro = un electrodo", x0, m + 4, { tam: 11, peso: 700, color: K.acento });
      const lx = x0 + C * paso + 16; let ly = y0 + 6;
      [["aqua", "electrodo de entrada (estímulo)"], ["tinta", "electrodo de salida (registro)"], ["fill", "actividad registrada"]].forEach(([k, s]) => {
        if (k === "fill") { c.fillStyle = "rgba(20,184,166,.8)"; c.fillRect(lx, ly - 9, 12, 12); } else { c.strokeStyle = k === "aqua" ? K.aqua : K.tinta; c.lineWidth = 2.2; c.strokeRect(lx, ly - 9, 12, 12); }
        s.split(" (").forEach((p, j) => txt(c, j ? "(" + p : p, lx + 18, ly + j * 13, { tam: 10.5 })); ly += 36; });
    });
    return L.parar;
  };

  /* ---------- codificación por tasa (interactiva) ---------- */
  ANIM.tasa = function (padre) {
    const L = lienzo(padre, { alto: 250 }); let val = 0.5, fase = 0;
    const ctl = controles(padre);
    const lab = h("label", "", 'valor del canal <input type="range" min="0" max="100" value="50"> <output></output>'); lab.style.marginLeft = "0"; ctl.appendChild(lab);
    const inp = lab.querySelector("input"), out = lab.querySelector("output");
    const upd = () => { val = inp.value / 100; out.textContent = `${(4 + 36 * val).toFixed(0)} Hz`; }; inp.oninput = upd; upd();
    let pulsos = [];
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, hz = 4 + 36 * val, VENT = 1.0, x0 = 120, x1 = W - 16, ym = H * 0.58;
      fase += dt * hz; while (fase >= 1) { fase -= 1; pulsos.push(t); } pulsos = pulsos.filter(p => p > t - VENT);
      // medidor de valor
      caja(c, 16, 30, 84, H - 60, K.tinta, "#fff"); c.fillStyle = K.aqua; const hv = (H - 64) * val; c.fillRect(18, H - 32 - hv, 80, hv);
      txt(c, val.toFixed(2), 58, 22, { tam: 13, peso: 700, al: "center" }); txt(c, "VALOR", 58, H - 14, { tam: 10, color: K.tenue, al: "center" });
      c.strokeStyle = K.tinta; c.lineWidth = 1.5; c.beginPath(); c.moveTo(102, H / 2); c.lineTo(x0 - 6, H / 2); c.stroke();
      txt(c, "→", x0 - 12, H / 2 + 5, { tam: 14, peso: 700, al: "center" });
      // tren de pulsos bifásicos
      c.strokeStyle = "rgba(4,47,46,.25)"; c.lineWidth = 1; c.beginPath(); c.moveTo(x0, ym); c.lineTo(x1, ym); c.stroke();
      c.strokeStyle = K.acento; c.lineWidth = 2;
      pulsos.forEach(p => { const x = x1 - (t - p) / VENT * (x1 - x0); c.beginPath(); c.moveTo(x - 3, ym); c.lineTo(x - 3, ym - 46); c.lineTo(x, ym - 46); c.lineTo(x, ym + 30); c.lineTo(x + 3, ym + 30); c.lineTo(x + 3, ym); c.stroke(); });
      txt(c, `TREN DE PULSOS · ${hz.toFixed(0)} pulsos por segundo`, x0, 22, { tam: 12, peso: 700, color: K.acento });
      txt(c, "75 mV", x0, ym - 52, { tam: 10, color: K.tenue }); txt(c, "← 1 s", x0, H - 12, { tam: 10, color: K.tenue }); txt(c, "ahora", x1, H - 12, { tam: 10, color: K.tenue, al: "right" });
      txt(c, "4 Hz", x0, H - 30, { tam: 10, color: K.tenue }); txt(c, "40 Hz", x1, H - 30, { tam: 10, color: K.tenue, al: "right" });
      c.fillStyle = K.palido; c.fillRect(x0 + 40, H - 38, x1 - x0 - 90, 6); c.fillStyle = K.tinta; c.fillRect(x0 + 40 + (x1 - x0 - 90) * val - 2, H - 41, 4, 12);
    });
    return L.parar;
  };

  /* ---------- Kaplan–Meier ilustrativo ---------- */
  ANIM.kaplan = function (padre) {
    const L = lienzo(padre, { alto: 320 });
    // tiempos de ejemplo fijos (c = censurada): E se recupera antes, A en medio, B casi nunca
    const ej = (lista) => lista.map(v => typeof v === "number" ? { t: v, c: false } : { t: v[0], c: true }).sort((a, b) => a.t - b.t);
    const G = { A: ej([9, 15, 21, 27, 33, 40, 47, 55, 64, [72], [100], [100]]),
                B: ej([24, 46, 71, [38], [100], [100], [100], [100], [100], [100], [100], [100]]),
                E: ej([3, 5, 7, 9, 11, 14, 17, 21, 26, 32, [100], [100]]) };
    const km = g => { let s = 1, n = g.length; const pts = [[0, 1]], cen = []; g.forEach(o => { if (o.c) { cen.push([o.t, s]); } else { pts.push([o.t, s]); s *= (n - 1) / n; pts.push([o.t, s]); } n--; }); pts.push([100, s]); return { pts, cen }; };
    const K2 = { A: km(G.A), B: km(G.B), E: km(G.E) };
    const est = { A: [K.tinta, 3, []], B: [K.acento, 2.2, [7, 5]], E: [K.aqua, 2.6, [2, 3]] };
    const nom = { A: "A · circuito cerrado", B: "B · sin retroalimentación", E: "E · red reentrenada" };
    L.bucle((c, t) => {
      const W = L.W, H = L.H, x0 = 60, y0 = 18, x1 = W - 190, y1 = H - 44, ciclo = 9, p = Math.min(1, (t % ciclo) / (ciclo * 0.7)) * 100;
      const X = v => x0 + (x1 - x0) * v / 100, Y = v => y1 - (y1 - y0) * v;
      ejes(c, x0, y0, x1, y1, "ventanas desde la deriva →", "sin recuperar");
      [0, .25, .5, .75, 1].forEach(v => txt(c, v.toFixed(2), x0 - 6, Y(v) + 4, { tam: 10, color: K.tenue, al: "right" }));
      Object.keys(K2).forEach(k => { const [col, gr, da] = est[k]; c.strokeStyle = col; c.lineWidth = gr; c.setLineDash(da); c.beginPath(); let ult = null;
        K2[k].pts.forEach(([tt, s], i) => { if (tt > p) return; i ? c.lineTo(X(tt), Y(s)) : c.moveTo(X(tt), Y(s)); ult = s; });
        if (ult != null) c.lineTo(X(p), Y(ult)); c.stroke(); c.setLineDash([]);
        K2[k].cen.forEach(([tt, s]) => { if (tt > p) return; c.strokeStyle = col; c.lineWidth = 1.6; c.beginPath(); c.moveTo(X(tt) - 4, Y(s)); c.lineTo(X(tt) + 4, Y(s)); c.moveTo(X(tt), Y(s) - 4); c.lineTo(X(tt), Y(s) + 4); c.stroke(); });
      });
      let ly = y0 + 10; Object.keys(nom).forEach(k => { const [col, gr, da] = est[k]; c.strokeStyle = col; c.lineWidth = gr; c.setLineDash(da); c.beginPath(); c.moveTo(x1 + 14, ly); c.lineTo(x1 + 40, ly); c.stroke(); c.setLineDash([]);
        txt(c, nom[k], x1 + 46, ly + 4, { tam: 10.5, peso: 700 }); ly += 22; });
      txt(c, "+  corrida censurada", x1 + 14, ly + 8, { tam: 10.5, color: K.tenue });
      txt(c, "baja antes = se recupera antes", x1 + 14, ly + 30, { tam: 10.5, color: K.tenue });
      txt(c, "n = 12 por brazo (ejemplo)", x1 + 14, ly + 46, { tam: 10.5, color: K.tenue });
    });
    return L.parar;
  };

  /* ---------- cinco brazos ---------- */
  ANIM.brazos = function (padre) {
    const L = lienzo(padre, { alto: 330 });
    const filas = [["A", "estímulo + retroalimentación", 1, 1, 0], ["B", "mismo estímulo, sin retroalimentación", 1, 0, 0], ["C", "sin estímulo", 0, 0, 0],
                   ["D", "red artificial congelada", 0, 0, 1], ["E", "red artificial reentrenada", 0, 0, 2]];
    L.bucle((c, t) => {
      const W = L.W, H = L.H, fh = (H - 20) / 5, x0 = 46, x1 = W - 16;
      filas.forEach(([k, d, est, ret, red], i) => {
        const y = 10 + i * fh, ym = y + fh / 2;
        c.fillStyle = k === "E" ? K.oscuro : K.tinta; c.fillRect(8, y + 6, 30, fh - 12); txt(c, k, 23, ym + 6, { tam: 18, peso: 700, color: "#fff", al: "center" });
        txt(c, d, x0 + 6, y + 18, { tam: 11.5, peso: 700 });
        c.strokeStyle = "rgba(4,47,46,.15)"; c.lineWidth = 1; c.beginPath(); c.moveTo(x0 + 6, ym + 10); c.lineTo(x1, ym + 10); c.stroke();
        if (red) { // red artificial
          const cx = x0 + 110, cy = ym + 10; c.strokeStyle = K.acento; c.lineWidth = 1;
          for (let a = 0; a < 3; a++) for (let b = 0; b < 2; b++) { c.beginPath(); c.moveTo(cx - 30, cy - 12 + a * 12); c.lineTo(cx + 30, cy - 6 + b * 12); c.stroke(); }
          for (let a = 0; a < 3; a++) { c.fillStyle = K.aqua; c.beginPath(); c.arc(cx - 30, cy - 12 + a * 12, 4, 0, 7); c.fill(); }
          for (let b = 0; b < 2; b++) { c.fillStyle = K.tinta; c.beginPath(); c.arc(cx + 30, cy - 6 + b * 12, 4, 0, 7); c.fill(); }
          if (red === 1) { txt(c, "pesos fijos: empeora tras la deriva", cx + 50, cy + 4, { tam: 11, color: K.tenue }); }
          else { const a = t * 3; c.strokeStyle = K.oscuro; c.lineWidth = 2; c.beginPath(); c.arc(cx + 62, cy, 8, a, a + 4.6); c.stroke(); txt(c, "se reentrena en línea: la referencia práctica", cx + 78, cy + 4, { tam: 11, color: K.tenue }); }
          return;
        }
        if (!est) { txt(c, "· · · sin estímulo: mide cuánto cambia el equipo o el cultivo solo", x0 + 6, ym + 14, { tam: 11, color: K.tenue }); return; }
        const fin = ret ? x1 - 134 : x1 - 6; for (let p = 0; p < 9; p++) { const x = x0 + 6 + ((p * 0.11 + t * 0.18) % 1) * (fin - x0 - 6); c.fillStyle = K.aqua; c.fillRect(x, ym + 2, 4, 16); }
        if (ret) { const f = (t % 2.4) < 0.25; c.fillStyle = f ? K.tinta : "rgba(4,47,46,.12)"; c.fillRect(x1 - 120, ym - 4, 110, 26);
          txt(c, "retroalimentación", x1 - 65, ym + 13, { tam: 10.5, peso: 700, color: f ? "#fff" : K.tinta, al: "center" }); }
      });
    });
    return L.parar;
  };

  /* ---------- detección de espigas por umbral ---------- */
  ANIM.espigas = function (padre) {
    const L = lienzo(padre, { alto: 330 }), sig = [], mk = []; let tt = 0, prox = 0.3;
    const fs = 600, sigma = 1;
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, x0 = 16, x1 = W - 16, VENT = 2;
      if (t - tt > VENT) { tt = t - VENT; prox = Math.max(prox, tt); }
      while (tt < t) { tt += 1 / fs; let v = gauss() * sigma * 0.9;
        if (tt > prox) { prox = tt + rnd(0.05, 0.4); sig.push(-rnd(6.5, 12)); sig.push(rnd(2, 4)); mk.push(tt); tt += 2 / fs; continue; }
        sig.push(v); }
      while (sig.length > VENT * fs) sig.shift(); while (mk.length && mk[0] < tt - VENT) mk.shift();
      const ym = H * 0.38, esc = (H * 0.28) / 12, X = i => x0 + (x1 - x0) * i / (VENT * fs);
      const T = -6 * sigma * 0.9;
      c.fillStyle = "rgba(20,184,166,.07)"; c.fillRect(x0, ym - 1.2 * esc * 3, x1 - x0, 2.4 * esc * 3);
      c.strokeStyle = K.acento; c.lineWidth = 1; c.beginPath(); sig.forEach((v, i) => { const p = [X(i), ym - v * esc]; i ? c.lineTo(...p) : c.moveTo(...p); }); c.stroke();
      c.setLineDash([6, 4]); c.strokeStyle = K.tinta; c.lineWidth = 1.6; c.beginPath(); c.moveTo(x0, ym - T * esc); c.lineTo(x1, ym - T * esc); c.stroke(); c.setLineDash([]);
      txt(c, "T = 6 × mediana(σ)", x1, ym - T * esc + 14, { tam: 11, peso: 700, al: "right" });
      txt(c, "SEÑAL DE UN ELECTRODO (filtrada > 100 Hz)", x0, 18, { tam: 11, peso: 700, color: K.acento });
      const yr = H * 0.72; txt(c, "ESPIGAS DETECTADAS", x0, yr - 14, { tam: 10.5, peso: 700, color: K.tenue });
      c.strokeStyle = K.tinta; c.lineWidth = 2; c.beginPath(); mk.forEach(m => { const x = x1 - (tt - m) / VENT * (x1 - x0); c.moveTo(x, yr - 8); c.lineTo(x, yr + 8); }); c.stroke();
      const n1 = mk.filter(m => m > tt - 1).length;
      c.strokeStyle = K.linea; c.lineWidth = 1; c.strokeRect(x0 + (x1 - x0) / 2, yr - 10, (x1 - x0) / 2, 20);
      txt(c, `ventana de 1 s: ${n1} espigas → tasa = ${n1} Hz`, x1, H - 14, { tam: 12, peso: 700, al: "right" });
    });
    return L.parar;
  };

  /* ---------- lectura congelada ---------- */
  ANIM.lectura = function (padre) {
    const L = lienzo(padre, { alto: 320 });
    const pat = [[.9, .7, .2, .1, .8, .3, .2, .6], [.2, .3, .9, .8, .1, .7, .8, .2]];
    const w = [1.6, 1.1, -1.4, -1.5, 1.3, -1.0, -1.2, 0.9];
    const fases = [["ANTES DE LA DERIVA", 0, "✓"], ["DERIVA: LA LECTURA FALLA", 1, "✗"], ["SI EL TEJIDO SE AJUSTA (HIPÓTESIS)", 2, "✓"]];
    let tasas = new Array(8).fill(.5);
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, ciclo = 5, f = Math.floor(t / ciclo) % 3, clase = Math.floor(t / (ciclo / 2)) % 2;
      let obj = pat[clase].slice();
      if (f === 1) obj = obj.map((v, i) => Math.min(1, Math.max(0, 1 - v + (i % 3 ? .1 : -.1))));
      tasas = tasas.map((v, i) => v + (obj[i] + Math.sin(t * 3 + i) * 0.04 - v) * Math.min(1, dt * 5));
      const z = tasas.reduce((s, v, i) => s + v * w[i], 0) - 0.1, p1 = 1 / (1 + Math.exp(-z * 2.2)), pred = p1 > .5 ? 0 : 1, ok = pred === clase;
      txt(c, fases[f][0], 14, 20, { tam: 12, peso: 700, color: f === 1 ? K.oscuro : K.acento });
      // tasas
      const bx = 14, by = 40, bw = Math.min(26, (W * 0.35) / 8), bh = H - 100;
      tasas.forEach((v, i) => { caja(c, bx + i * (bw + 4), by, bw, bh, K.linea, "#fff", 1); c.fillStyle = K.aqua; c.fillRect(bx + i * (bw + 4), by + bh * (1 - v), bw, bh * v); txt(c, "E" + (i + 1), bx + i * (bw + 4) + bw / 2, by + bh + 14, { tam: 9.5, color: K.tenue, al: "center" }); });
      txt(c, "TASAS POR ELECTRODO", bx, H - 18, { tam: 10.5, peso: 700, color: K.tenue });
      // pesos congelados
      const cx = bx + 8 * (bw + 4) + 30, cw = Math.max(120, W * 0.22);
      c.strokeStyle = K.acento; c.lineWidth = 1; tasas.forEach((v, i) => { c.globalAlpha = .25 + v * .6; c.beginPath(); c.moveTo(bx + i * (bw + 4) + bw / 2, by - 4); c.quadraticCurveTo(cx - 10, by - 20, cx, H / 2 - 10); c.stroke(); }); c.globalAlpha = 1;
      caja(c, cx, H / 2 - 50, cw, 90, K.tinta, K.fondo, 2);
      txt(c, "REGRESIÓN LOGÍSTICA", cx + cw / 2, H / 2 - 30, { tam: 11, peso: 700, al: "center" });
      txt(c, "pesos congelados", cx + cw / 2, H / 2 - 14, { tam: 10.5, color: K.tenue, al: "center" });
      txt(c, "hash 3f9a·c12e", cx + cw / 2, H / 2 + 6, { tam: 11, peso: 700, color: K.oscuro, al: "center" });
      txt(c, "no se reentrena", cx + cw / 2, H / 2 + 24, { tam: 10.5, color: K.tenue, al: "center" });
      // salida
      const ox = cx + cw + 30, ow = W - ox - 14;
      c.strokeStyle = K.tinta; c.lineWidth = 1.5; c.beginPath(); c.moveTo(cx + cw, H / 2 - 5); c.lineTo(ox - 6, H / 2 - 5); c.stroke();
      [["clase 0", p1], ["clase 1", 1 - p1]].forEach(([s, v], i) => { const y = H / 2 - 44 + i * 34; caja(c, ox, y, ow, 22, K.linea, "#fff", 1); c.fillStyle = i === pred ? K.tinta : K.aqua3; c.fillRect(ox, y, ow * v, 22); txt(c, s, ox + 6, y + 15, { tam: 10.5, peso: 700, color: i === pred && v > .3 ? "#fff" : K.tinta }); });
      txt(c, `etiqueta real: clase ${clase}`, ox, H / 2 + 22, { tam: 10.5, color: K.tenue });
      txt(c, ok ? "✓ ACIERTO" : "✗ ERROR", ox, H / 2 + 50, { tam: 18, peso: 700, color: ok ? K.acento : K.oscuro });
    });
    return L.parar;
  };

  /* ---------- datos sintéticos con deriva ---------- */
  ANIM.datos = function (padre) {
    const L = lienzo(padre, { alto: 330 }); let deriva = false, tDer = 0;
    const ctl = controles(padre);
    const b = boton(ctl, "▸ APLICAR DERIVA", () => { deriva = !deriva; tDer = performance.now() / 1000; b.textContent = deriva ? "↺ QUITAR DERIVA" : "▸ APLICAR DERIVA"; b.classList.toggle("activo", deriva); });
    const fr = [1.1, 1.7, 0.8, 2.3, 1.4, 0.6, 1.9, 1.2];
    L.bucle((c, t) => {
      const W = L.W, H = L.H, x0 = 46, x1 = W - 14, VENT = 8, ch = (H - 40) / 8;
      for (let k = 0; k < VENT; k++) { const s = Math.floor(t) - k, cl = (s * 7919) % 3 === 0 ? 1 : 0; const xa = x1 - (t - s) / VENT * (x1 - x0), xb = xa + (x1 - x0) / VENT;
        c.fillStyle = cl ? "rgba(20,184,166,.13)" : "rgba(4,47,46,.03)"; c.fillRect(Math.max(x0, xa), 18, Math.min(x1, xb) - Math.max(x0, xa), H - 36);
        if (xa > x0) txt(c, "clase " + cl, xa + 4, H - 6, { tam: 9.5, color: K.tenue }); }
      for (let j = 0; j < 8; j++) {
        const ym = 18 + ch * (j + .5); txt(c, "C" + (j + 1), x0 - 8, ym + 4, { tam: 10, color: K.tenue, al: "right" });
        c.strokeStyle = j % 2 ? K.acento : K.tinta; c.lineWidth = 1.2; c.beginPath();
        for (let x = x0; x <= x1; x += 2) { const s = t - (x1 - x) / (x1 - x0) * VENT, cl = (Math.floor(s) * 7919) % 3 === 0 ? 1 : 0;
          const dr = deriva && s > tDer ? 1 : 0;
          const v = Math.sin(s * fr[j] * (2 + dr * 1.3) + j) * (0.32 + cl * 0.12 * (j % 2 ? 1 : -1)) + (dr ? (j % 3 - 1) * 0.25 : 0) + Math.sin(s * 13 + j * 5) * 0.06;
          const y = ym - v * ch * 0.9; x === x0 ? c.moveTo(x, y) : c.lineTo(x, y); }
        c.stroke();
      }
      if (deriva) { const xd = x1 - (t - tDer) / VENT * (x1 - x0); if (xd > x0) { c.strokeStyle = K.tinta; c.lineWidth = 2; c.setLineDash([5, 4]); c.beginPath(); c.moveTo(xd, 14); c.lineTo(xd, H - 18); c.stroke(); c.setLineDash([]); txt(c, "DERIVA", xd + 4, 14, { tam: 11, peso: 700 }); } }
      txt(c, "8 CANALES · ventanas de 1 s", x0, 12, { tam: 10.5, peso: 700, color: K.acento });
    });
    return L.parar;
  };

  /* ---------- Pong (DishBrain) ---------- */
  ANIM.pong = function (padre) {
    const L = lienzo(padre, { alto: 330 });
    const b = { x: .5, y: .5, vx: .38, vy: .27 }; let pal = .5, msg = "", tmsg = -9, estado = 0, aciertos = 0, fallos = 0;
    const elec = Array.from({ length: 8 }, () => 0), mot = [0, 0];
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, gw = Math.min(W * 0.5, (H - 80) * 1.2), gh = gw / 1.2, gx = 16, gy = 30;
      b.x += b.vx * dt; b.y += b.vy * dt; if (b.y < 0.02 || b.y > .98) b.vy *= -1; if (b.x > .98) b.vx *= -1;
      const objetivo = b.y + Math.sin(t * 1.7) * 0.22; pal += Math.sign(objetivo - pal) * Math.min(Math.abs(objetivo - pal), dt * 0.8);
      mot[0] = Math.max(0, objetivo - pal); mot[1] = Math.max(0, pal - objetivo);
      if (b.x < 0.04) { if (Math.abs(b.y - pal) < 0.13) { b.vx = Math.abs(b.vx); msg = "ACIERTO → estímulo predecible"; estado = 1; aciertos++; } else { b.x = .5; b.y = Math.random(); b.vx = Math.abs(b.vx); msg = "FALLO → estímulo aleatorio"; estado = 2; fallos++; } tmsg = t; }
      // juego
      c.fillStyle = K.tinta; c.fillRect(gx, gy, gw, gh);
      c.fillStyle = "#fff"; c.fillRect(gx + 6, gy + (pal - .13) * gh, 5, .26 * gh); c.beginPath(); c.arc(gx + b.x * gw, gy + b.y * gh, 5, 0, 7); c.fill();
      txt(c, "PONG SIMULADO", gx, gy - 10, { tam: 11, peso: 700, color: K.acento });
      // chip con regiones
      const cx = gx + gw + 26, cw = W - cx - 14, cy = gy, ch = gh;
      caja(c, cx, cy, cw, ch, K.tinta, "#fff", 1.5); txt(c, "CULTIVO SOBRE HD-MEA", cx, cy - 10, { tam: 11, peso: 700, color: K.acento });
      const en = t - tmsg < 0.6;
      // sensorial: 8 electrodos; el lugar dice la altura de la pelota y la tasa, la distancia
      for (let i = 0; i < 8; i++) {
        const cerca = Math.abs(i / 7 - b.y) < 0.15 ? (1 - b.x) : 0;
        let a = Math.random() < (4 + 36 * cerca) * dt ? 1 : elec[i] * Math.exp(-dt * 8);
        if (en && estado === 1) a = ((t * 10) % 1) < .5 ? 1 : .2;
        if (en && estado === 2) a = Math.random();
        elec[i] = a;
        const ex = cx + 14 + (i % 4) * ((cw - 28) / 4), ey = cy + 18 + Math.floor(i / 4) * 30;
        c.fillStyle = `rgba(20,184,166,${0.15 + a * 0.85})`; c.fillRect(ex, ey, (cw - 28) / 4 - 6, 22);
      }
      txt(c, "zona sensorial: dónde está la pelota", cx + 14, cy + 90, { tam: 10, color: K.tenue });
      ["sube", "baja"].forEach((s, i) => { const ex = cx + 14 + i * (cw - 28) / 2, ey = cy + ch - 62; const a = Math.min(1, mot[i] * 4);
        c.fillStyle = `rgba(4,47,46,${0.1 + a * 0.8})`; c.fillRect(ex, ey, (cw - 28) / 2 - 8, 30); txt(c, "motora: " + s, ex + 4, ey + 46, { tam: 10, color: K.tenue }); });
      if (t - tmsg < 1.4) { c.fillStyle = estado === 1 ? K.acento : K.oscuro; c.fillRect(gx, gy + gh + 8, gw, 24); txt(c, msg, gx + gw / 2, gy + gh + 25, { tam: 12, peso: 700, color: "#fff", al: "center" }); }
      txt(c, `aciertos ${aciertos} · fallos ${fallos}`, W - 14, H - 8, { tam: 10, color: K.tenue, al: "right" });
    });
    return L.parar;
  };

  /* ---------- reservorio (Brainoware) ---------- */
  ANIM.reservorio = function (padre) {
    const L = lienzo(padre, { alto: 330 }), r = semilla(21), N = 36;
    const nodos = Array.from({ length: N }, (_, i) => { const a = r() * Math.PI * 2, d = Math.sqrt(r()); return { x: Math.cos(a) * d, y: Math.sin(a) * d, s: 0 }; });
    const Wr = nodos.map(() => nodos.map(() => r() < 0.12 ? gauss(r) * 0.45 : 0)), Win = nodos.map(() => gauss(r) * 0.9);
    const hist = [];
    L.bucle((c, t, dt) => {
      const W = L.W, H = L.H, u = Math.sin(t * 2.1) * 0.6 + Math.sin(t * 5.3) * 0.3 + (Math.floor(t / 2) % 2 ? .3 : -.3);
      hist.push([t, u]); while (hist.length && hist[0][0] < t - 2.5) hist.shift();
      const nuevo = nodos.map((n, i) => Math.tanh(Win[i] * u + nodos.reduce((s, m, j) => s + Wr[i][j] * m.s, 0)));
      nodos.forEach((n, i) => n.s += (nuevo[i] - n.s) * Math.min(1, dt * 6));
      // entrada
      const ix = 14, iw = W * 0.2, ym = H / 2;
      txt(c, "ENTRADA", ix, 20, { tam: 11, peso: 700, color: K.acento }); txt(c, "(p. ej., voz)", ix, 34, { tam: 10, color: K.tenue });
      c.strokeStyle = K.tinta; c.lineWidth = 1.6; c.beginPath(); hist.forEach(([s0, v], i) => { const p = [ix + iw * (1 - (t - s0) / 2.5), ym - v * 50]; i ? c.lineTo(...p) : c.moveTo(...p); }); c.stroke();
      // reservorio
      const rx = W * 0.46, R = Math.min(H * 0.38, W * 0.2);
      c.fillStyle = "rgba(204,251,241,.55)"; c.beginPath(); c.arc(rx, ym, R * 1.12, 0, 7); c.fill(); c.strokeStyle = K.oscuro; c.lineWidth = 1.5; c.stroke();
      txt(c, "ORGANOIDE = RESERVORIO", rx, ym - R * 1.12 - 8, { tam: 11, peso: 700, al: "center", color: K.oscuro });
      txt(c, "no se entrena", rx, ym + R * 1.12 + 18, { tam: 10.5, al: "center", color: K.tenue });
      nodos.forEach((n, i) => Wr[i].forEach((w, j) => { if (!w) return; c.strokeStyle = `rgba(15,118,110,${0.1 + Math.abs(nodos[j].s) * 0.35})`; c.lineWidth = .8; c.beginPath(); c.moveTo(rx + n.x * R, ym + n.y * R); c.lineTo(rx + nodos[j].x * R, ym + nodos[j].y * R); c.stroke(); }));
      c.strokeStyle = "rgba(4,47,46,.35)"; c.lineWidth = 1; c.beginPath(); c.moveTo(ix + iw + 4, ym); c.lineTo(rx - R * 1.12, ym); c.stroke();
      nodos.forEach(n => { const a = Math.abs(n.s); c.fillStyle = a > .5 ? K.aqua : K.acento; c.beginPath(); c.arc(rx + n.x * R, ym + n.y * R, 3 + a * 4, 0, 7); c.fill(); });
      // lectura
      const ox = W * 0.74, ow = W - ox - 14;
      nodos.forEach((n, i) => { if (i % 4) return; c.strokeStyle = "rgba(4,47,46,.18)"; c.beginPath(); c.moveTo(rx + n.x * R, ym + n.y * R); c.lineTo(ox, ym); c.stroke(); });
      caja(c, ox, ym - 34, ow, 68, K.tinta, K.fondo, 2);
      txt(c, "LECTURA", ox + ow / 2, ym - 12, { tam: 11, peso: 700, al: "center" }); txt(c, "sí se entrena", ox + ow / 2, ym + 4, { tam: 10.5, color: K.tenue, al: "center" });
      const k = nodos.reduce((s, n, i) => s + n.s * (i % 2 ? 1 : -1), 0) > 0 ? "A" : "B";
      txt(c, "hablante " + k, ox + ow / 2, ym + 24, { tam: 12, peso: 700, al: "center", color: K.acento });
    });
    return L.parar;
  };

  /* ================================================================ marcas en el cartel */
  function marcar() {
    document.querySelectorAll("[data-exp]").forEach(el => {
      if (!porId[el.dataset.exp] || el.classList.contains("exp-hot")) return;
      el.classList.add("exp-hot");
      if (getComputedStyle(el).position === "static") el.style.position = "relative";
      el.setAttribute("role", "button"); el.tabIndex = 0;
      el.setAttribute("aria-label", "Abrir expediente: " + porId[el.dataset.exp].titulo);
      const chip = h("span", "exp-chip", "+"); chip.setAttribute("aria-hidden", "true"); el.appendChild(chip);
      el.addEventListener("click", e => { if (e.target.closest("button:not(.exp-abrir), input, a")) return; e.stopPropagation(); abrir(el.dataset.exp, el); });
      el.addEventListener("keydown", e => { if (e.key === "Enter" || e.key === " ") { e.preventDefault(); abrir(el.dataset.exp, el); } });
    });
    document.querySelectorAll("[data-abre]:not([data-listo])").forEach(b => { b.dataset.listo = "1"; b.addEventListener("click", e => { e.stopPropagation(); abrir(b.dataset.abre, b.closest("[data-exp]") || b); }); });
  }
  marcar();
  window.Expedientes = { abrir, cerrar, ids: orden, marcar };   // marcar(): el modo edición la repite tras cambiar un texto
})();
