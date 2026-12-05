/* Modo edición del cartel: editar el texto, mover y eliminar bloques, y guardar los cambios.

   - Cada bloque editable lleva data-ed="id". Los cambios se guardan como
     { id: { html, dx, dy, oculto } } en assets/ediciones.js (window.EDICIONES), que se aplica
     al cargar la página para todos: cartel en línea, PDF y presentación.
   - El modo edición aparece con ?editar en la dirección o al abrir el cartel con editar.py
     (servidor local, puerto 8765). Con el servidor, cada cambio se guarda solo en el archivo del
     proyecto y «Publicar» genera el PDF y lo sube a GitHub. Sin servidor, «Guardar» descarga
     ediciones.js para copiarlo en assets/.
   - Mientras tanto, cada cambio queda también en el navegador (localStorage) por si se cierra la página. */
(function () {
  "use strict";
  const BASE = window.EDICIONES || { version: 1, elementos: {} };
  const CLAVE = "cartel-ediciones-v1";
  const MM = 3.7795275591;
  const PUERTO = "8765";
  const PUEDE = /[?&#]editar\b/.test(location.search + location.hash) || location.port === PUERTO;
  const clonar = o => JSON.parse(JSON.stringify(o));
  const q = id => document.querySelector(`[data-ed="${CSS.escape(id)}"]`);

  const originales = {};
  document.querySelectorAll("[data-ed]").forEach(el => { originales[el.dataset.ed] = el.innerHTML; });

  let estado = clonar(BASE.elementos || {});
  let editando = false, sel = null, servidor = false, enArchivo = true;
  const historial = [], rehacer = [];

  // ------------------------------------------------------------ aplicar cambios
  function limpio(el) {
    const c = el.cloneNode(true);
    c.querySelectorAll(".exp-chip, .ed-ui").forEach(x => x.remove());
    c.querySelectorAll("*").forEach(x => {
      if (x.classList.contains("exp-hot")) {          // atributos que agrega expedientes.js
        ["role", "tabindex", "aria-label"].forEach(a => x.removeAttribute(a));
        if (x.style.position === "relative") x.style.removeProperty("position");
      }
      x.classList.remove("exp-hot", "exp-activo", "ed-sel", "ed-texto");
      if (!x.classList.length) x.removeAttribute("class");
      ["contenteditable", "data-listo", "spellcheck"].forEach(a => x.removeAttribute(a));
      if (x.getAttribute("style") === "") x.removeAttribute("style");
    });
    return c.innerHTML;
  }
  function aplicar(id) {
    const el = q(id); if (!el) return false;
    const d = estado[id] || {};
    let cambioHtml = false;
    if (d.html != null) {
      if (el.dataset.edHtml !== d.html) { el.innerHTML = d.html; cambioHtml = true; }
      el.dataset.edHtml = d.html;
    } else if (el.dataset.edHtml != null) {
      el.innerHTML = originales[id]; delete el.dataset.edHtml; cambioHtml = true;
    }
    el.style.translate = d.dx || d.dy ? `${d.dx || 0}px ${d.dy || 0}px` : "";
    el.style.display = d.oculto ? "none" : "";
    el.classList.toggle("ed-movido", !!(d.dx || d.dy));
    return cambioHtml;
  }
  function aplicarTodo() {
    let html = false;
    const ids = new Set([...Object.keys(estado), ...Object.keys(originales)]);
    ids.forEach(id => { html = aplicar(id) || html; });
    if (html && window.Expedientes && window.Expedientes.marcar) window.Expedientes.marcar();
  }

  // ------------------------------------------------------------ borrador en el navegador
  function leerBorrador() { try { return JSON.parse(localStorage.getItem(CLAVE) || "null"); } catch (e) { return null; } }
  function escribirBorrador() { try { localStorage.setItem(CLAVE, JSON.stringify({ elementos: estado, fecha: Date.now() })); } catch (e) { /* sin espacio */ } }
  function borrarBorrador() { try { localStorage.removeItem(CLAVE); } catch (e) { /* nada */ } }

  if (PUEDE) {
    const b = leerBorrador();
    if (b && JSON.stringify(b.elementos) !== JSON.stringify(estado)) { estado = b.elementos; enArchivo = false; }
  }
  aplicarTodo();
  if (!PUEDE) return;

  // ------------------------------------------------------------ interfaz
  const h = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  const boton = (txt, titulo, fn) => { const b = h("button", "", txt); b.title = titulo || ""; b.addEventListener("click", e => { e.stopPropagation(); fn(e); }); return b; };

  const entrar = h("button", "", "✎ Editar"); entrar.id = "b-editar"; entrar.title = "Editar, mover o eliminar elementos del cartel";
  const barra = document.querySelector(".barra"); if (barra) barra.prepend(entrar);
  entrar.addEventListener("click", () => activar(!editando));

  const panel = h("div", "ed-ui ed-panel");
  const cab = h("div", "ed-cab"); cab.append(h("b", "", "MODO EDICIÓN"));
  const estadoTxt = h("span", "ed-estado"); cab.append(estadoTxt);
  const fila = h("div", "ed-fila");
  const bDeshacer = boton("↶ Deshacer", "Ctrl+Z", deshacer);
  const bRehacer = boton("↷ Rehacer", "Ctrl+Y", rehacerFn);
  const bElim = boton("Eliminados (0) ▾", "Ver y restaurar los elementos eliminados", () => lista.classList.toggle("abierta"));
  const bGuardar = boton("Guardar", "Ctrl+S", guardar);
  const bPublicar = boton("Publicar en GitHub", "Genera el PDF y sube el cartel a GitHub Pages", publicar);
  const bTodo = boton("Restaurar todo", "Deshace todas las ediciones (se puede volver con Deshacer)", () => {
    if (!Object.keys(estado).length) return;
    if (!confirm("¿Quitar todas las ediciones y volver al cartel original?")) return;
    registrar(); estado = {}; aplicarTodo(); cambio();
  });
  const bSalir = boton("Salir", "Salir del modo edición", () => activar(false));
  bPublicar.className = "ed-pub";
  fila.append(bDeshacer, bRehacer, bElim, bGuardar, bPublicar, bTodo, bSalir);
  const lista = h("div", "ed-lista");
  const ayuda = h("div", "ed-ayuda",
    "Clic: seleccionar · Doble clic: editar el texto · Arrastrar lo seleccionado: mover · Flechas: mover 1 mm (Mayús: 10 mm) · Supr: eliminar · Esc: soltar");
  panel.append(cab, fila, lista, ayuda);
  document.body.append(panel);

  const herr = h("div", "ed-ui ed-herr");
  const hMover = h("span", "ed-asa", "✥ mover"); hMover.title = "Arrastra para mover";
  const hTexto = boton("✎ Texto", "Editar el texto (doble clic)", () => sel && editarTexto(sel));
  const hPadre = boton("⬑ Bloque", "Seleccionar el bloque que lo contiene (p. ej., toda la tabla con su título)", () => {
    const p = sel && sel.parentElement && sel.parentElement.closest("[data-ed]"); if (p) seleccionar(p);
  });
  const hPos = boton("⌖ Posición", "Devolverlo a su lugar original", () => { if (!sel) return; const d = estado[sel.dataset.ed]; if (!d || !(d.dx || d.dy)) return; registrar(); delete d.dx; delete d.dy; fin(sel.dataset.ed); });
  const hOrig = boton("↺ Original", "Quitar todas sus ediciones", () => { if (!sel || !estado[sel.dataset.ed]) return; registrar(); delete estado[sel.dataset.ed]; fin(sel.dataset.ed); });
  const hBorrar = boton("🗑 Eliminar", "Eliminar (Supr)", () => sel && eliminar(sel));
  herr.append(hMover, hTexto, hPadre, hPos, hOrig, hBorrar);
  document.body.append(herr);

  // servidor local de edición (editar.py)
  fetch("/api/estado", { cache: "no-store" }).then(r => r.ok ? r.json() : null).then(j => {
    servidor = !!(j && j.ok); bPublicar.hidden = !(servidor && j.git);
    if (servidor && !enArchivo) guardarLuego();
    pintarEstado();
  }).catch(() => { bPublicar.hidden = true; pintarEstado(); });
  if (/[?&#]editar\b/.test(location.search + location.hash) || location.port === PUERTO) setTimeout(() => activar(true), 300);

  function activar(si) {
    editando = si;
    document.body.classList.toggle("editando", si);
    entrar.classList.toggle("activo", si);
    if (!si) { terminarTexto(); seleccionar(null); }
    pintarEstado();
  }

  function pintarEstado(msg) {
    const n = Object.values(estado).filter(d => d.oculto).length;
    bElim.textContent = `Eliminados (${n}) ▾`;
    bDeshacer.disabled = !historial.length; bRehacer.disabled = !rehacer.length;
    estadoTxt.textContent = msg || (enArchivo ? (servidor ? "Guardado en el proyecto ✓" : "Sin cambios pendientes")
                                              : (servidor ? "Guardando…" : "Cambios guardados en este navegador · usa «Guardar»"));
    lista.replaceChildren(...Object.entries(estado).filter(([, d]) => d.oculto).map(([id]) => {
      const f = h("div", "ed-item"); const t = (q(id) ? q(id).textContent : id).trim().replace(/\s+/g, " ");
      f.append(h("span", "", t ? t.slice(0, 60) + (t.length > 60 ? "…" : "") : id),
               boton("Restaurar", "", () => { registrar(); delete estado[id].oculto; fin(id); }));
      return f;
    }));
    if (!n) lista.append(h("div", "ed-item vacio", "No hay elementos eliminados."));
  }

  // ------------------------------------------------------------ selección y herramientas
  function seleccionar(el) {
    if (sel) sel.classList.remove("ed-sel");
    sel = el && el.dataset.ed ? el : null;
    if (sel) sel.classList.add("ed-sel");
    if (sel) {
      hPadre.hidden = !(sel.parentElement && sel.parentElement.closest("[data-ed]"));
      hTexto.hidden = !!sel.querySelector("[data-ed]");
    }
    ubicarHerr();
  }
  function ubicarHerr() {
    if (!sel || !editando || sel.style.display === "none") { herr.classList.remove("visible"); return; }
    const r = sel.getBoundingClientRect();
    herr.classList.add("visible");
    const hw = herr.offsetWidth, hh = herr.offsetHeight;
    herr.style.left = Math.max(6, Math.min(innerWidth - hw - 6, r.left)) + "px";
    herr.style.top = (r.top - hh - 6 > 70 ? r.top - hh - 6 : Math.min(innerHeight - hh - 6, r.bottom + 6)) + "px";
  }
  addEventListener("cartel-vista", ubicarHerr);
  addEventListener("resize", ubicarHerr);

  function registrar() { historial.push(JSON.stringify(estado)); if (historial.length > 200) historial.shift(); rehacer.length = 0; }
  function deshacer() { if (!historial.length) return; terminarTexto(); rehacer.push(JSON.stringify(estado)); estado = JSON.parse(historial.pop()); aplicarTodo(); cambio(); }
  function rehacerFn() { if (!rehacer.length) return; terminarTexto(); historial.push(JSON.stringify(estado)); estado = JSON.parse(rehacer.pop()); aplicarTodo(); cambio(); }
  function dato(id) { return (estado[id] = estado[id] || {}); }
  function fin(id) {
    if (estado[id] && !Object.keys(estado[id]).length) delete estado[id];
    if (aplicar(id) && window.Expedientes) window.Expedientes.marcar();
    cambio();
  }
  function cambio() {
    Object.keys(estado).forEach(id => { if (!Object.keys(estado[id]).length) delete estado[id]; });
    enArchivo = JSON.stringify(estado) === JSON.stringify(BASE.elementos || {});
    escribirBorrador(); pintarEstado(); ubicarHerr();
    if (servidor) guardarLuego();
  }
  function eliminar(el) {
    terminarTexto(); registrar(); dato(el.dataset.ed).oculto = true; const id = el.dataset.ed; seleccionar(null); fin(id);
  }

  // ------------------------------------------------------------ texto
  let enTexto = null, htmlAntes = null;
  function editarTexto(el, x, y) {
    if (el.querySelector("[data-ed]")) return;
    terminarTexto();
    enTexto = el; htmlAntes = limpio(el);
    el.classList.add("ed-texto");
    el.contentEditable = "true"; el.spellcheck = true;
    el.querySelectorAll(".exp-chip").forEach(c => { c.contentEditable = "false"; });
    el.focus();
    if (x != null && document.caretRangeFromPoint) {
      const r = document.caretRangeFromPoint(x, y);
      if (r) { const s = getSelection(); s.removeAllRanges(); s.addRange(r); }
    }
    herr.classList.remove("visible");
  }
  function terminarTexto() {
    if (!enTexto) return;
    const el = enTexto; enTexto = null;
    el.removeAttribute("contenteditable"); el.classList.remove("ed-texto");
    const nuevo = limpio(el);
    if (nuevo !== htmlAntes) {
      historial.push(JSON.stringify(estado)); rehacer.length = 0;
      const id = el.dataset.ed;
      if (nuevo === originales[id]) { delete dato(id).html; delete el.dataset.edHtml; }
      else { dato(id).html = nuevo; el.dataset.edHtml = nuevo; }
      cambio();
    }
    ubicarHerr();
  }

  // ------------------------------------------------------------ ratón y teclado
  const dentro = t => t.closest && t.closest("#cartel") && !t.closest(".ed-ui");
  document.addEventListener("click", e => {
    if (!editando || !dentro(e.target)) return;
    if (e.target.closest('[contenteditable="true"]')) { e.stopPropagation(); return; }
    e.preventDefault(); e.stopPropagation();
    if (trasArrastre) { trasArrastre = false; return; }      // el clic que cierra un arrastre no cambia la selección
    terminarTexto();
    seleccionar(e.target.closest("[data-ed]"));
  }, true);
  document.addEventListener("dblclick", e => {
    if (!editando || !dentro(e.target)) return;
    const el = e.target.closest("[data-ed]"); if (!el) return;
    e.preventDefault(); e.stopPropagation();
    if (el.querySelector("[data-ed]")) { seleccionar(el); return; }
    seleccionar(el); editarTexto(el, e.clientX, e.clientY);
  }, true);

  let arrastre = null, trasArrastre = false;
  function iniciarArrastre(e, el) {
    e.preventDefault(); e.stopPropagation();
    const d = estado[el.dataset.ed] || {};
    arrastre = { el, x: e.clientX, y: e.clientY, dx: d.dx || 0, dy: d.dy || 0, movido: false };
  }
  document.addEventListener("pointerdown", e => {
    if (!editando || e.button > 0) return;
    if (e.target === hMover && sel) { iniciarArrastre(e, sel); return; }
    if (!dentro(e.target) || e.target.closest('[contenteditable="true"]')) return;
    const el = e.target.closest("[data-ed]");
    if (el && el === sel) iniciarArrastre(e, el);
  }, true);
  addEventListener("pointermove", e => {
    if (!arrastre) return;
    const s = window.Cartel ? window.Cartel.escala() : 1;
    const mx = (e.clientX - arrastre.x) / s, my = (e.clientY - arrastre.y) / s;
    if (!arrastre.movido && Math.hypot(mx * s, my * s) < 3) return;
    if (!arrastre.movido) { registrar(); arrastre.movido = true; document.body.classList.add("ed-arrastrando"); }
    const d = dato(arrastre.el.dataset.ed);
    d.dx = Math.round(arrastre.dx + mx); d.dy = Math.round(arrastre.dy + my);
    aplicar(arrastre.el.dataset.ed); ubicarHerr();
  });
  addEventListener("pointerup", () => {
    if (!arrastre) return;
    const a = arrastre; arrastre = null; document.body.classList.remove("ed-arrastrando");
    if (a.movido) { trasArrastre = true; setTimeout(() => { trasArrastre = false; }, 0); fin(a.el.dataset.ed); }
  });

  document.addEventListener("keydown", e => {
    if (!editando) return;
    const mod = e.ctrlKey || e.metaKey;
    if (enTexto) {
      if (e.key === "Escape") { e.preventDefault(); terminarTexto(); }
      else if (mod && e.key.toLowerCase() === "s") { e.preventDefault(); terminarTexto(); guardar(); }
      e.stopPropagation();          // que las teclas no abran expedientes ni hagan zoom mientras se escribe
      return;
    }
    if (e.target.closest && e.target.closest("input, textarea")) return;
    if (mod && e.key.toLowerCase() === "z" && !e.shiftKey) { e.preventDefault(); deshacer(); return; }
    if (mod && (e.key.toLowerCase() === "y" || (e.key.toLowerCase() === "z" && e.shiftKey))) { e.preventDefault(); rehacerFn(); return; }
    if (mod && e.key.toLowerCase() === "s") { e.preventDefault(); guardar(); return; }
    if (!sel) return;
    if (e.key === "Delete" || e.key === "Backspace") { e.preventDefault(); e.stopPropagation(); eliminar(sel); }
    else if (e.key === "Escape") seleccionar(null);
    else if (e.key === "Enter") { e.preventDefault(); e.stopPropagation(); editarTexto(sel); }
    else if (e.key.startsWith("Arrow")) {
      e.preventDefault(); e.stopPropagation();
      const p = (e.shiftKey ? 10 : 1) * MM, d = dato(sel.dataset.ed);
      registrar();
      if (e.key === "ArrowLeft") d.dx = Math.round((d.dx || 0) - p);
      if (e.key === "ArrowRight") d.dx = Math.round((d.dx || 0) + p);
      if (e.key === "ArrowUp") d.dy = Math.round((d.dy || 0) - p);
      if (e.key === "ArrowDown") d.dy = Math.round((d.dy || 0) + p);
      if (!d.dx) delete d.dx; if (!d.dy) delete d.dy;
      fin(sel.dataset.ed);
    }
  }, true);
  addEventListener("beforeunload", e => { terminarTexto(); if (!enArchivo && !servidor) { e.preventDefault(); e.returnValue = ""; } });

  // ------------------------------------------------------------ guardar y publicar
  const datos = () => ({ version: 1, elementos: estado });
  let reloj = null;
  function guardarLuego() { clearTimeout(reloj); reloj = setTimeout(guardar, 700); }
  async function guardar() {
    terminarTexto();
    if (servidor) {
      try {
        const r = await fetch("/api/guardar", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(datos()) });
        if (!r.ok) throw new Error(await r.text());
        BASE.elementos = clonar(estado); enArchivo = true; borrarBorrador(); pintarEstado();
      } catch (err) { pintarEstado("No se pudo guardar en el proyecto: " + err.message); }
      return;
    }
    const txt = "window.EDICIONES = " + JSON.stringify(datos(), null, 1) + ";\n";
    const a = h("a"); a.href = URL.createObjectURL(new Blob([txt], { type: "text/javascript" })); a.download = "ediciones.js";
    document.body.append(a); a.click(); a.remove();
    pintarEstado("Se descargó ediciones.js: cópialo en la carpeta assets del proyecto.");
  }
  async function publicar() {
    if (!servidor) return;
    await guardar();
    if (!confirm("Se generará el PDF y se subirá el cartel con tus cambios a GitHub Pages (tarda alrededor de un minuto). ¿Publicar?")) return;
    bPublicar.disabled = true; pintarEstado("Publicando: generando el PDF y subiendo a GitHub…");
    try {
      const r = await fetch("/api/publicar", { method: "POST", headers: { "Content-Type": "application/json" }, body: "{}" });
      const j = await r.json();
      pintarEstado(j.ok ? "Publicado ✓ · el sitio se actualiza en 1 o 2 minutos" : "No se pudo publicar: " + (j.error || ""));
      if (!j.ok) console.warn(j);
    } catch (err) { pintarEstado("No se pudo publicar: " + err.message); }
    bPublicar.disabled = false;
  }
})();
