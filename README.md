# Readaptación de una red neuronal viva ante la deriva de datos

**Diseño experimental de viabilidad con lectura congelada.**

Cartel científico (90 × 120 cm) con modelos 3D en movimiento, generado con **Python**.
Estudio de viabilidad: no presenta resultados ni demuestra adaptación, eficiencia o
ventaja frente al silicio.

- **Cartel interactivo (destino del QR):** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/
- **Bibliografía y protocolo:** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/referencias.html
- **PDF de impresión:** [`cartel-90x120.pdf`](cartel-90x120.pdf)

## Uso en pantalla
- **Zoom:** rueda del ratón, botones + / − o pellizco; arrastrar desplaza; tecla 0 ajusta el cartel completo.
- **Expedientes:** cada marca **+** abre una carpeta con figuras, videos y animaciones; ← → recorre, Esc cierra.
- **Modelos 3D:** arrastrar gira; las pestañas cambian de modelo.

Contenido de los expedientes en `cartel/expedientes.py`; solo existen en pantalla.

## Modo edición (editar, mover y eliminar elementos)
Doble clic en `editar-cartel.cmd` (o `python editar.py`): abre el cartel en http://127.0.0.1:8765/?editar.
- **Clic** selecciona un bloque; **doble clic** edita su texto; **arrastrar** lo seleccionado lo mueve;
  flechas lo mueven 1 mm (Mayús: 10 mm); **Supr** lo elimina; **Ctrl+Z** deshace.
- «Eliminados» permite restaurar lo borrado y «↺ Original» quita las ediciones de un bloque.
- Cada cambio se guarda solo en `assets/ediciones.js`, que el cartel aplica al cargarse (pantalla, PDF y GitHub Pages).
- **Publicar en GitHub** genera el PDF con los cambios y los sube al sitio.

Sin el servidor local, `?editar` al final de la dirección también activa el modo edición; en ese caso
«Guardar» descarga `ediciones.js` para copiarlo en `assets/`.

## Cómo regenerarlo
```bash
pip install -r requirements.txt
python -m playwright install chromium   # solo la primera vez
python generar_cartel.py --pdf
```
Todo el texto está en `cartel/contenido.py`; el diseño en `cartel/plantilla.py`;
los diagramas en `cartel/diagramas.py`; el QR en `cartel/qr.py`; el PDF y las imágenes
fijas de los modelos en `cartel/render.py`. El navegador no ejecuta Python, así que el
dibujo en movimiento de los modelos usa un archivo pequeño en JavaScript (`assets/modelos3d.js`)
que Python incrusta en la página.

## Estructura
Sigue el cartel de ejemplo del curso: título centrado y autoría; dos columnas de prosa justificada con
encabezados en línea (Resumen.- · Palabras clave.- · Revisión de la literatura.- · Método.- ·
Resultados esperados.- · Conclusiones.- · Referencias); figuras numeradas con pie debajo, tablas numeradas
con título encima y citas numéricas [n] en orden de aparición (16 fuentes; la versión completa, con DOI,
está en la página de bibliografía).

## Estilo visual
Una sola tipografía monoespaciada (Anonymous Pro, licencia OFL) y una sola gama de color, verde aqua;
imágenes tramadas (dithering Floyd–Steinberg, `cartel/imagenes.py`).

## Créditos
Figuras de Kagan et al. (2022) y Jordan et al. (2024) bajo licencia CC BY 4.0, adaptadas (tramado). Modelos 3D y
diagramas: elaboración propia (el de Brainoware es un esquema).
