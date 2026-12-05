"""Tratamiento de imágenes al estilo de impresión técnica: tramado (dithering) monocromo."""
import pathlib

from PIL import Image, ImageOps, ImageEnhance

FOSFORO = (255, 255, 255)   # zonas claras
FONDO = (4, 47, 46)         # punto de trama aqua profundo


def tramar(origen: pathlib.Path, destino: pathlib.Path, ancho=520, contraste=1.35):
    """Escala de grises → contraste → tramado Floyd–Steinberg a 1 bit → punto azul tinta sobre blanco."""
    im = Image.open(origen).convert("L")
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Contrast(im).enhance(contraste)
    alto = round(im.height * ancho / im.width)
    im = im.resize((ancho, alto), Image.LANCZOS)
    bits = im.convert("1")                      # Floyd–Steinberg por defecto
    color = Image.new("RGB", bits.size, FONDO)
    color.paste(Image.new("RGB", bits.size, FOSFORO), mask=bits)
    # se amplía sin suavizar para que el punto de la trama se vea nítido al imprimir
    color = color.resize((ancho * 3, alto * 3), Image.NEAREST)
    color.save(destino, optimize=True)
