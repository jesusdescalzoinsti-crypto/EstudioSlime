#!/usr/bin/env python3
"""Genera una hoja de sprites a partir de una secuencia PNG grabada con Movie Maker.

Ejemplo (ciclo del slime grabado a 30 fps; un fotograma de cada tres):
    python hoja_sprites.py render/ciclo --salida salidas/hoja_slime.png

Pasos que realiza:
  1. Ordena los PNG de la carpeta (frame00000000.png, frame00000001.png...).
  2. Elige N fotogramas: inicio, inicio+paso, inicio+2*paso...
  3. Recorta un cuadrado alrededor del centro indicado.
  4. Reduce cada recorte al tamano final (vecino mas proximo, sin difuminar).
  5. Convierte en transparente el color de fondo (color clave) y los une en horizontal.
"""
import argparse
import glob
import os
import sys

from PIL import Image


def main() -> None:
    p = argparse.ArgumentParser(description="Hoja de sprites a partir de una secuencia PNG")
    p.add_argument("carpeta", help="carpeta con la secuencia, por ejemplo render/ciclo")
    p.add_argument("--prefijo", default="frame", help="prefijo de los PNG (por defecto: frame)")
    p.add_argument("--inicio", type=int, default=1, help="indice del primer fotograma elegido (0 = el primero)")
    p.add_argument("--paso", type=int, default=3, help="separacion entre fotogramas elegidos")
    p.add_argument("--n", type=int, default=6, help="numero de fotogramas de la hoja")
    p.add_argument("--centro", default="640,360", help="centro del recorte en la captura, formato X,Y")
    p.add_argument("--recorte", type=int, default=128, help="lado del recorte cuadrado, en pixeles")
    p.add_argument("--tam", type=int, default=64, help="lado de cada fotograma en la hoja")
    p.add_argument("--clave", default="FF00FF", help="color de fondo a hacer transparente (hex)")
    p.add_argument("--sin-clave", action="store_true", help="no hacer transparente ningun color")
    p.add_argument("--salida", default="salidas/hoja_slime.png", help="archivo PNG de salida")
    a = p.parse_args()

    archivos = sorted(glob.glob(os.path.join(a.carpeta, f"{a.prefijo}*.png")))
    if not archivos:
        sys.exit(f"No hay archivos {a.prefijo}*.png en {a.carpeta}")

    cx, cy = (int(v) for v in a.centro.split(","))
    m = a.recorte // 2
    caja = (cx - m, cy - m, cx + m, cy + m)
    clave = tuple(int(a.clave[i:i + 2], 16) for i in (0, 2, 4))

    hoja = Image.new("RGBA", (a.tam * a.n, a.tam), (0, 0, 0, 0))
    for i in range(a.n):
        k = a.inicio + i * a.paso
        if k >= len(archivos):
            sys.exit(f"Faltan fotogramas: se pide el {k} y solo hay {len(archivos)}")
        img = Image.open(archivos[k]).convert("RGBA").crop(caja)
        if a.tam != a.recorte:
            img = img.resize((a.tam, a.tam), Image.NEAREST)
        if not a.sin_clave:
            img.putdata([(0, 0, 0, 0) if px[:3] == clave else px for px in img.getdata()])
        hoja.paste(img, (i * a.tam, 0))
        print(f"fotograma {i}: {os.path.basename(archivos[k])}")

    os.makedirs(os.path.dirname(a.salida) or ".", exist_ok=True)
    hoja.save(a.salida)
    print(f"Hoja guardada en {a.salida} ({hoja.width} x {hoja.height} px)")


if __name__ == "__main__":
    main()
