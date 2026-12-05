"""Código QR en SVG (OpenCV) con verificación de lectura."""
import pathlib

import cv2
import numpy as np


def guardar_svg(texto: str, destino: pathlib.Path, color="#13224a", margen=4):
    params = cv2.QRCodeEncoder_Params()
    params.correction_level = cv2.QRCodeEncoder_CORRECT_LEVEL_M
    m = cv2.QRCodeEncoder.create(params).encode(texto)

    # comprobar que el código se lee antes de guardarlo
    img = cv2.copyMakeBorder(cv2.resize(m, None, fx=10, fy=10, interpolation=cv2.INTER_NEAREST),
                             40, 40, 40, 40, cv2.BORDER_CONSTANT, value=255)
    leido, _, _ = cv2.QRCodeDetector().detectAndDecode(img)
    if leido != texto:
        raise RuntimeError("El QR generado no se pudo leer")

    oscuro = m < 128
    n = m.shape[0]
    rects = []
    for y in range(n):
        x = 0
        while x < n:
            if oscuro[y, x]:
                x0 = x
                while x < n and oscuro[y, x]:
                    x += 1
                rects.append(f'<rect x="{x0 + margen}" y="{y + margen}" width="{x - x0}" height="1"/>')
            else:
                x += 1
    lado = n + 2 * margen
    destino.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {lado} {lado}" shape-rendering="crispEdges">'
        f'<rect width="100%" height="100%" fill="#fff"/><g fill="{color}">{"".join(rects)}</g></svg>', encoding="utf-8")
