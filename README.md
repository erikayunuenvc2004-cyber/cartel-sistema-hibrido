# Hacia un sistema híbrido biológico-electrónico

Cartel científico (90 × 120 cm) con modelos 3D en movimiento, generado con **Python**.

- **Cartel interactivo (para presentar):** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/
- **Referencias (destino del QR):** https://erikayunuenvc2004-cyber.github.io/cartel-sistema-hibrido/referencias.html
- **PDF de impresión:** [`cartel-90x120.pdf`](cartel-90x120.pdf)

## Cómo presentarlo
Abre el enlace del cartel, pulsa **Pantalla completa** y deja que los modelos giren solos.
Arrastra cualquier modelo para moverlo; las pestañas cambian entre la propuesta, DishBrain,
Brainoware y Neuroplatform, y **Ver en grande** abre el modelo a pantalla completa.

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

## Estructura (IMRYD / CLIDi)
1 Abstract · 2 Introduction and Problem Statement · 3 Objetivo general · 4 Trabajador del conocimiento ·
5 Metodología · 6 Modelo 3D central · 7 Evidencia publicada · 8 Tabla comparativa ·
9 Conclusiones y líneas futuras · 10 Referencias.

## Créditos
Figuras de Kagan et al. (2022) y Jordan et al. (2024) bajo licencia CC BY 4.0. Modelos 3D y
diagramas: elaboración propia (el de Brainoware es un esquema).
