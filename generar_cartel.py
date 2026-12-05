#!/usr/bin/env python3
"""Genera el cartel científico «Hacia un sistema híbrido biológico-electrónico».

Uso:
    python generar_cartel.py          # HTML del cartel, página de referencias y QR
    python generar_cartel.py --pdf    # además: imágenes de los modelos 3D y PDF de 90 × 120 cm

Salidas (en esta carpeta, listas para GitHub Pages):
    index.html            cartel interactivo para presentar (modelos 3D en movimiento)
    referencias.html      bibliografía y protocolo completo (enlazada desde el cartel)
    cartel-90x120.pdf     versión de impresión
"""
import argparse
import pathlib

from cartel import contenido, imagenes, plantilla, qr

RAIZ = pathlib.Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", action="store_true", help="genera también las imágenes de los modelos y el PDF")
    args = ap.parse_args()

    qr.guardar_svg(contenido.URL_SITIO, RAIZ / "assets" / "qr-cartel.svg")
    img = RAIZ / "assets" / "img"
    for nombre in ["kagan2022_fig2G_sem", "jordan2024_fig1C_organoide_sem", "jordan2024_fig1D_organoide_mea"]:
        imagenes.tramar(img / f"{nombre}.png", img / f"{nombre}_hud.png")
    (RAIZ / "index.html").write_text(plantilla.cartel_html(), encoding="utf-8")
    (RAIZ / "referencias.html").write_text(plantilla.referencias_html(), encoding="utf-8")
    print("✔ index.html, referencias.html y QR →", contenido.URL_SITIO)

    if args.pdf:
        from cartel import render
        render.imagenes_modelos(RAIZ, [k for k, _ in contenido.MODELOS])
        render.pdf(RAIZ, RAIZ / "cartel-90x120.pdf")
        render.metadatos(RAIZ / "cartel-90x120.pdf", f"{contenido.TITULO} {contenido.SUBTITULO}", contenido.AUTORES,
                         contenido.MATERIA, "biocomputación, organoides, HD-MEA, circuito cerrado, deriva de datos")
        print("✔ cartel-90x120.pdf")


if __name__ == "__main__":
    main()
