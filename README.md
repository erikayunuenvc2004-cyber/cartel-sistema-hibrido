# ¿Se re-adapta a la deriva una red neuronal viva?

**Diseño de un experimento de viabilidad con lectura congelada.**

Cartel científico (90 × 120 cm) con modelos 3D en movimiento, generado con **Python**.
Estudio de viabilidad: no presenta resultados ni demuestra adaptación, eficiencia o
ventaja frente al silicio.

- **Cartel interactivo (para presentar):** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/
- **Referencias (destino del QR):** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/referencias.html
- **PDF de impresión:** [`cartel-90x120.pdf`](cartel-90x120.pdf)

## Cómo presentarlo
Abre el enlace del cartel, pulsa **Pantalla completa** y deja que los modelos giren solos.
Arrastra cualquier modelo para moverlo; las pestañas cambian entre la propuesta, DishBrain,
Brainoware y Neuroplatform, y **Ver en grande** abre el modelo a pantalla completa.

## Expedientes interactivos (para presentar)
Cada zona del cartel con una marca **+** abre una carpeta lateral con más detalle: quién lo hizo, por qué importa,
fotos reales, videos y animaciones (organoide 3D, deriva y recuperación, espigas, bucle cerrado, Pong, reservorio,
curvas de Kaplan–Meier). Las carpetas de las columnas 1 y 2 salen por la derecha; las de la columna 3, por la izquierda.

- **Abrir:** clic en cualquier zona con **+** (fotos, pilares del método, hipótesis, brazos, filas de la tabla, modelos 3D…).
- **Recorrer:** flechas ← → pasan al expediente anterior o siguiente; **Esc** cierra.
- **Fotos:** clic para ampliarlas; «Color original» quita el duotono aqua.
- **Marcas +** (barra superior) oculta o muestra las marcas.
- Los videos se cargan de YouTube y las fotos externas de Wikimedia Commons: **necesitan internet**.
- Las animaciones marcadas «Ilustración · no son datos» no son resultados.

Contenido en `cartel/expedientes.py`; diseño en `assets/expedientes.css`; animaciones en `assets/expedientes.js`.
Solo existen en pantalla: el PDF de impresión no cambia.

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
09 Conclusiones · Bibliografía (QR, 13 fuentes en formato Harvard).

## Estilo visual
FUI/HUD (interfaz técnica de ciencia ficción) en versión clara: fondo blanco, una sola tipografía
monoespaciada (Anonymous Pro, licencia OFL), paneles de línea fina con esquinas de visor, rejilla técnica,
imágenes tramadas (dithering Floyd–Steinberg, `cartel/imagenes.py`) y una sola gama de color, verde aqua (las categorías se distinguen por tono y etiqueta).

## Créditos
Figuras de Kagan et al. (2022) y Jordan et al. (2024) bajo licencia CC BY 4.0, adaptadas (tramado). Modelos 3D y
diagramas: elaboración propia (el de Brainoware es un esquema).
