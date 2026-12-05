#!/usr/bin/env python3
"""Genera el cartel científico «Readaptación de una red neuronal viva ante la deriva de datos».

Uso:
    python generar_cartel.py          # HTML del cartel, página de referencias y QR
    python generar_cartel.py --pdf    # además: imágenes de los modelos 3D y PDF de 90 × 120 cm
    python generar_cartel.py --solo-pdf   # solo el PDF (lo usa «Publicar» del modo edición)

Salidas (en esta carpeta, listas para GitHub Pages):
    index.html            cartel interactivo para presentar (modelos 3D en movimiento)
    referencias.html      bibliografía y protocolo completo (enlazada desde el cartel)
    cartel-90x120.pdf     versión de impresión
"""
import argparse
import pathlib

from cartel import contenido, plantilla

RAIZ = pathlib.Path(__file__).resolve().parent


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pdf", action="store_true", help="genera también las imágenes de los modelos y el PDF")
    ap.add_argument("--solo-pdf", action="store_true", help="solo el PDF, con las ediciones guardadas")
    args = ap.parse_args()
    if args.solo_pdf:
        return pdf()
    from cartel import imagenes, qr      # requieren OpenCV y Pillow; el PDF solo no los necesita

    qr.guardar_svg(contenido.URL_SITIO, RAIZ / "assets" / "qr-cartel.svg")
    img = RAIZ / "assets" / "img"
    for nombre in ["kagan2022_fig2G_sem", "jordan2024_fig1C_organoide_sem", "jordan2024_fig1D_organoide_mea"]:
        imagenes.tramar(img / f"{nombre}.png", img / f"{nombre}_hud.png")
    (RAIZ / "index.html").write_text(plantilla.cartel_html(), encoding="utf-8", newline=chr(10))
    (RAIZ / "referencias.html").write_text(plantilla.referencias_html(), encoding="utf-8", newline=chr(10))
    print("listo: index.html, referencias.html y QR ->", contenido.URL_SITIO)

    if args.pdf:
        from cartel import render
        render.imagenes_modelos(RAIZ, [k for k, _ in contenido.MODELOS])
        pdf()


def pdf():
    from cartel import render
    render.pdf(RAIZ, RAIZ / "cartel-90x120.pdf")
    render.metadatos(RAIZ / "cartel-90x120.pdf", f"{contenido.TITULO}: {contenido.SUBTITULO.lower()}", contenido.AUTORES,
                     contenido.MATERIA, "biocomputación, organoides, HD-MEA, circuito cerrado, deriva de datos")
    print("listo: cartel-90x120.pdf")


if __name__ == "__main__":
    main()
