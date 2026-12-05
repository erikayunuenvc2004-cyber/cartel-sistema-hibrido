# ¿Se re-adapta a la deriva una red neuronal viva?

**Diseño de un experimento de viabilidad con lectura congelada.**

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
01 Resumen · 02 Problema y pregunta · 03 Objetivo e hipótesis · 04 Trabajador del conocimiento ·
05 Metodología · 06 Modelo 3D central · 07 Evidencia vs. propuesta · 08 Diseño experimental ·
09 Conclusiones · Bibliografía (QR al cartel interactivo; 16 fuentes en formato Harvard).

## Estilo visual
FUI/HUD (interfaz técnica de ciencia ficción) en versión clara: fondo blanco, una sola tipografía
monoespaciada (Anonymous Pro, licencia OFL), paneles de línea fina con esquinas de visor, rejilla técnica,
imágenes tramadas (dithering Floyd–Steinberg, `cartel/imagenes.py`) y una sola gama de color, verde aqua (las categorías se distinguen por tono y etiqueta).

## Créditos
Figuras de Kagan et al. (2022) y Jordan et al. (2024) bajo licencia CC BY 4.0, adaptadas (tramado). Modelos 3D y
diagramas: elaboración propia (el de Brainoware es un esquema).
