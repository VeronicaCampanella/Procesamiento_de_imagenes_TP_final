import os
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image

ROOT_DIR = Path(r"c:\Users\Vero\Desktop\Proyecto Final")
OUTPUT_DIR = ROOT_DIR / "Imagenes Procesadas"
OUTPUT_DIR.mkdir(exist_ok=True)


def sanitizar_nombre(nombre):
    caracteres = []
    for caracter in nombre:
        if caracter.isalnum() or caracter in "._- ":
            caracteres.append(caracter)
        else:
            caracteres.append("_")
    return "".join(caracteres).strip()


def guardar_imagen_procesada(ruta_origen, imagen_procesada, tecnicas_aplicadas):
    nombre_base = Path(ruta_origen).stem
    tecnicas_unicas = []
    for tecnica in tecnicas_aplicadas:
        if tecnica not in tecnicas_unicas:
            tecnicas_unicas.append(tecnica)

    if tecnicas_unicas:
        nombre_base += " - " + " - ".join(tecnicas_unicas)

    nombre_base = sanitizar_nombre(nombre_base)
    ruta_salida = OUTPUT_DIR / f"{nombre_base}.png"
    contador = 1

    while ruta_salida.exists():
        ruta_salida = OUTPUT_DIR / f"{nombre_base} ({contador}).png"
        contador += 1

    if isinstance(imagen_procesada, Image.Image):
        imagen_guardar = imagen_procesada
    else:
        arreglo = np.array(imagen_procesada)
        if arreglo.ndim == 2:
            imagen_guardar = Image.fromarray(arreglo, mode="L")
        elif arreglo.ndim == 3 and arreglo.shape[2] == 1:
            imagen_guardar = Image.fromarray(arreglo[:, :, 0], mode="L")
        else:
            imagen_guardar = Image.fromarray(arreglo)

    imagen_guardar.save(ruta_salida)
    return ruta_salida


def abrir_carpeta_procesadas():
    try:
        if hasattr(os, "startfile"):
            os.startfile(str(OUTPUT_DIR))
        else:
            subprocess.Popen(["xdg-open", str(OUTPUT_DIR)])
    except Exception as error:
        print(f"No se pudo abrir la carpeta de imágenes procesadas: {error}")
